"""
风格提取器模块
从文本中提取风格特征，生成 style.json
"""
import json
import os
import httpx
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()


class StyleExtractor:
    """风格提取器类"""
    
    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY 未配置，请在 .env 文件中设置")
        
        self.base_dir = Path(__file__).parent / "project_styles"
        self.base_dir.mkdir(exist_ok=True)
    
    def ensure_project_dir(self, project_name: str) -> Path:
        """确保项目目录存在"""
        project_dir = self.base_dir / project_name
        project_dir.mkdir(exist_ok=True)
        return project_dir
    
    async def extract_style(self, text: str, project_name: str) -> Dict[str, Any]:
        """
        从文本中提取风格特征
        
        Args:
            text: 输入文本
            project_name: 项目名称
            
        Returns:
            风格特征字典
        """
        if not text or not text.strip():
            raise ValueError("输入文本不能为空")
        
        # 构造风格提取的 prompt（专门针对微信公众号时政评论类文章）
        prompt = f"""你是一位专业的文本风格分析专家，擅长分析微信公众号时政评论类文章（特别是"牛弹琴"等深度时评类公众号）的写作风格。

请仔细分析以下文本，提取其独特的写作风格特征。重点关注以下维度：

## 分析维度

### 1. 语气基调（tone）
- 整体语气：理性分析、客观叙述、时政评论、轻讽调侃、严肃庄重等
- 作者立场：中立观察、倾向性表达、批判性思维等
- 语言温度：冷峻、温和、激烈、克制等

### 2. 句式结构（sentence_structure）
- 句子长度偏好：短句为主、长句为主、长短结合
- 句式类型：简单句、复合句、复杂句的使用比例
- 时政深度评论类的典型句式：如"这背后...""值得注意的是...""更关键的是..."
- 是否喜欢使用重复句、排比句、反问句等

### 3. 用词习惯（wording）
- 词汇风格：口语化、书面化、半口语化
- 常用词汇：高频出现的词汇和短语
- 专业术语使用：时政术语、外交术语、经济术语等
- 网络用语：是否使用网络流行语、表情符号等
- 短句使用频率：是否偏好短句表达

### 4. 段落结构（paragraph_style）
- 段落长度：短段落、中段落、长段落
- 段落组织规律：总分总、递进式、并列式等
- 段落间逻辑关系：因果、转折、并列、递进等
- 段落开头方式：是否固定模式

### 5. 叙述套路（narrative_pattern）
- 常用表达套路：如"先讲事实 → 再讲背景 → 最后点评"
- 文章结构：开头方式、中间展开、结尾方式
- 信息呈现顺序：时间顺序、逻辑顺序、重要性顺序等
- 转折方式：常见的转折词、转折句式

### 6. 情绪表达（emotion）
- 情绪表达节奏：情绪起伏、高潮设置、情绪控制
- 情感强度：强烈、适中、克制
- 情绪变化：是否有多层次的情绪表达

### 7. 修辞手法（rhetoric）
- 常见隐喻：使用的比喻、象征、暗示等
- 引用方式：是否引用历史、人物、典故、数据等
- 修辞技巧：对比、排比、设问、反问等
- 语言风格：是否使用双关、反讽等

### 8. 典型示例（examples）
- 常见开场方式：列举3-5个典型的开头句式
- 常见转折方式：列举3-5个典型的转折句式
- 典型句式：列举5-10个最能代表该风格的句子

## 待分析文本

{text[:5000]}

## 输出要求

请严格按照以下 JSON 格式返回分析结果，确保所有字段都有具体内容：

{{
    "tone": "语气基调的详细描述，包括整体语气、作者立场、语言温度等，例如：'理性客观的时政评论风格，以中立观察者视角分析国际时政，语言克制冷静，偶尔带有轻讽调侃，但整体保持严肃庄重'",
    "sentence_structure": "句式结构的详细描述，包括句子长度偏好、句式类型、典型句式等，例如：'偏好短句和中等长度句子，长短结合，常用'这背后...''值得注意的是...''更关键的是...'等时政评论典型句式，善于使用排比和反问句增强表达力'",
    "wording": "用词习惯的详细描述，包括词汇风格、常用词汇、专业术语、口语化程度等，例如：'半口语化表达，常用'其实''确实''当然'等口语化词汇，频繁使用时政术语如'博弈''格局''态势'，偶尔使用网络用语增加亲和力'",
    "paragraph_style": "段落结构的详细描述，包括段落长度、组织规律、逻辑关系等，例如：'以短段落为主，段落间采用递进式逻辑，常用'首先...其次...最后...'或'一方面...另一方面...'的结构，段落开头常以事实或数据引入'",
    "narrative_pattern": "叙述套路的详细描述，包括常用表达套路、文章结构、信息呈现顺序等，例如：'典型套路：先讲最新事实/事件 → 分析背景原因 → 引用历史或他国案例 → 最后进行深度点评和预测。转折常用'但''然而''不过'等词，善于通过'这背后'引出深层分析'",
    "emotion": "情绪表达的详细描述，包括情绪节奏、情感强度、情绪变化等，例如：'情绪表达克制理性，节奏平稳，在关键处适度加强语气，通过事实和逻辑而非情绪化语言表达观点，整体保持客观冷静的基调'",
    "rhetoric": "修辞手法的详细描述，包括隐喻、引用方式、修辞技巧等，例如：'善于使用历史典故和人物故事作为论据，常用比喻和象征手法，如'棋局''博弈''风暴'等隐喻，引用数据、专家观点、历史事件增强说服力，善用对比和排比'",
    "examples": [
        "常见开场方式示例1",
        "常见开场方式示例2",
        "常见转折方式示例1",
        "常见转折方式示例2",
        "典型句式示例1",
        "典型句式示例2",
        "典型句式示例3",
        "典型句式示例4",
        "典型句式示例5"
    ]
}}

注意：
1. 所有字段都必须填写，不能为空
2. examples 数组应包含至少8-10个典型示例
3. 描述要具体、详细，避免空泛
4. 确保返回的是有效的 JSON 格式"""

        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    "https://api.deepseek.com/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": "deepseek-chat",
                        "messages": [
                            {
                                "role": "system",
                                "content": "你是一位资深的文本风格分析专家，特别擅长分析微信公众号时政评论类文章的写作风格。你能够深入洞察文章的语气基调、句式结构、用词习惯、段落组织、叙述套路、情绪表达和修辞手法等各个维度。请仔细分析文本，提取其独特的风格特征，并以严格的 JSON 格式返回分析结果。确保返回的是有效的、完整的 JSON 格式，所有字段都必须填写。"
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        "temperature": 0.2,
                        "max_tokens": 4000
                    }
                )

                if response.status_code != 200:
                    raise Exception(f"DeepSeek API 错误: {response.text}")

                data = response.json()
                result_text = data.get("choices", [{}])[0].get("message", {}).get("content", "")

                if not result_text:
                    raise Exception("DeepSeek API 返回空结果")

                # 尝试解析 JSON（可能包含 markdown 代码块）
                result_text = result_text.strip()
                if result_text.startswith("```"):
                    # 移除 markdown 代码块标记
                    lines = result_text.split("\n")
                    result_text = "\n".join(lines[1:-1]) if len(lines) > 2 else result_text
                if result_text.startswith("```json"):
                    lines = result_text.split("\n")
                    result_text = "\n".join(lines[1:-1]) if len(lines) > 2 else result_text

                # 解析 JSON
                try:
                    style_data = json.loads(result_text)
                except json.JSONDecodeError:
                    # 如果解析失败，尝试提取 JSON 部分
                    import re
                    json_match = re.search(r'\{.*\}', result_text, re.DOTALL)
                    if json_match:
                        style_data = json.loads(json_match.group())
                    else:
                        raise Exception("无法解析风格数据为 JSON 格式")

                # 保存到文件
                project_dir = self.ensure_project_dir(project_name)
                style_file = project_dir / "style.json"
                
                with open(style_file, 'w', encoding='utf-8') as f:
                    json.dump(style_data, f, ensure_ascii=False, indent=2)
                
                return style_data

        except httpx.TimeoutException:
            raise Exception("请求超时，请稍后重试")
        except httpx.RequestError as e:
            raise Exception(f"网络请求错误: {str(e)}")
        except Exception as e:
            raise Exception(f"提取风格失败: {str(e)}")
    
    def get_style(self, project_name: str) -> Dict[str, Any]:
        """
        获取项目的风格配置
        
        Args:
            project_name: 项目名称
            
        Returns:
            风格配置字典
        """
        style_file = self.base_dir / project_name / "style.json"
        
        if not style_file.exists():
            raise FileNotFoundError(f"项目 '{project_name}' 的风格文件不存在")
        
        with open(style_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def list_projects(self) -> list:
        """列出所有项目"""
        projects = []
        if self.base_dir.exists():
            for item in self.base_dir.iterdir():
                if item.is_dir() and (item / "style.json").exists():
                    projects.append(item.name)
        return projects

