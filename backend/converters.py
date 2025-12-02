"""
文本转换器模块
根据风格模板转换文本
"""
import json
import os
import httpx
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class TextConverter:
    """文本转换器类"""
    
    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY 未配置，请在 .env 文件中设置")
        
        self.base_dir = Path(__file__).parent / "project_styles"
    
    def load_style(self, project_name: str) -> dict:
        """
        加载指定项目的风格配置
        
        Args:
            project_name: 项目名称
            
        Returns:
            风格配置字典
        """
        style_file = self.base_dir / project_name / "style.json"
        
        if not style_file.exists():
            raise FileNotFoundError(f"项目 '{project_name}' 的风格文件不存在，请先提取风格")
        
        with open(style_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def build_prompt(self, text: str, style_data: dict) -> str:
        """
        构建转换 prompt
        
        Args:
            text: 输入文本
            style_data: 风格配置数据
            
        Returns:
            完整的 prompt 字符串
        """
        # 支持新旧两种格式
        # 新格式：tone, sentence_structure, wording, paragraph_style, narrative_pattern, emotion, rhetoric, examples
        # 旧格式：word_features, sentence_features, emotional_tone, etc.
        
        if 'tone' in style_data:
            # 新格式
            examples_text = '\n'.join([f"- {ex}" for ex in style_data.get('examples', [])])
            
            style_description = f"""你是一位资深的文本风格转换专家，专门负责将文本转换为微信公众号时政评论类文章的风格。

## 核心任务

将用户输入的文本，按照以下风格特征进行"仿写"转换，生成一篇可以直接发布到公众号的文章。

## 风格特征（请仔细学习并模仿）

### 语气基调（Tone）
{style_data.get('tone', '未指定')}

### 句式结构（Sentence Structure）
{style_data.get('sentence_structure', '未指定')}

### 用词习惯（Wording）
{style_data.get('wording', '未指定')}

### 段落结构（Paragraph Style）
{style_data.get('paragraph_style', '未指定')}

### 叙述套路（Narrative Pattern）
{style_data.get('narrative_pattern', '未指定')}

### 情绪表达（Emotion）
{style_data.get('emotion', '未指定')}

### 修辞手法（Rhetoric）
{style_data.get('rhetoric', '未指定')}

### 典型示例（参考学习，但不要直接复制）
{examples_text if examples_text else '无示例'}

## 转换要求（必须严格遵守）

### 1. 保留原文信息
- **完全保留**原文的核心事实、数据、观点、逻辑关系
- 不能添加原文没有的信息
- 不能删除原文的重要信息
- 不能改变原文的基本观点和立场

### 2. 模仿风格特征（仿写，不是复制）
- **语气基调**：严格按照风格特征中的语气基调进行表达，如理性分析、客观叙述、轻讽调侃等
- **句式结构**：模仿该风格的句子长度、句式类型、典型句式模式
- **用词习惯**：使用该风格的常用词汇、专业术语、口语化程度
- **段落结构**：按照该风格的段落组织规律、段落长度、逻辑关系进行组织
- **叙述套路**：遵循该风格的叙述套路，如"先讲事实→再讲背景→最后点评"
- **情绪表达**：模仿该风格的情绪节奏、情感强度、情绪变化
- **修辞手法**：使用该风格常见的隐喻、引用方式、修辞技巧

### 3. 仿写原则（重要）
- **不能直接复制** style.json 中 examples 里的句子
- 要**学习**这些示例的句式结构、表达方式、语言风格
- 然后**仿写**出类似风格但内容全新的句子
- 例如：如果示例是"这背后，其实..."，你可以仿写成"这背后，实际上..."或"这背后，本质上..."，但不能直接复制

### 4. 输出质量
- 文章必须**清晰通顺**，可以直接发布到公众号
- 段落间逻辑清晰，过渡自然
- 语言流畅，符合中文表达习惯
- 保持该风格的独特韵味和表达特色

### 5. 文章结构
- 如果原文有明确的段落结构，尽量保持
- 如果原文结构不清晰，按照该风格的段落组织规律重新组织
- 确保文章有合适的开头、主体、结尾

## 待转换文本

{text}

## 输出要求

请直接输出转换后的完整文章，要求：
1. 完全保留原文的核心信息和观点
2. 严格按照上述风格特征进行仿写转换
3. 不能直接复制 examples 中的句子，要学习后仿写
4. 文章清晰通顺，可直接发布公众号
5. 不要添加任何说明、注释或标记"""
        else:
            # 旧格式（向后兼容）
            style_description = f"""请根据以下风格特征，将用户输入的文本转换为符合该风格的表达方式：

## 风格特征

### 用词特征
- 常用词汇: {', '.join(style_data.get('word_features', {}).get('common_vocabulary', []))}
- 专业术语: {', '.join(style_data.get('word_features', {}).get('professional_terms', []))}
- 语言风格: {style_data.get('word_features', {}).get('language_style', '未指定')}
- 正式程度: {style_data.get('word_features', {}).get('formality', '未指定')}

### 句式特征
- 平均长度: {style_data.get('sentence_features', {}).get('average_length', '未指定')}
- 句式结构: {style_data.get('sentence_features', {}).get('sentence_structure', '未指定')}
- 常用模式: {', '.join(style_data.get('sentence_features', {}).get('common_patterns', []))}

### 情绪基调
- 整体情绪: {style_data.get('emotional_tone', {}).get('overall_mood', '未指定')}
- 表达方式: {style_data.get('emotional_tone', {}).get('expression_style', '未指定')}

### 举例方式
- 频率: {style_data.get('example_style', {}).get('frequency', '未指定')}
- 方法: {style_data.get('example_style', {}).get('method', '未指定')}
- 典型模式: {', '.join(style_data.get('example_style', {}).get('typical_patterns', []))}

### 段落结构
- 组织方式: {style_data.get('paragraph_structure', {}).get('organization', '未指定')}
- 平均长度: {style_data.get('paragraph_structure', {}).get('average_length', '未指定')}
- 逻辑关系: {style_data.get('paragraph_structure', {}).get('logical_relationship', '未指定')}

### 行文节奏
- 节奏: {style_data.get('writing_rhythm', {}).get('pace', '未指定')}
- 变化: {style_data.get('writing_rhythm', {}).get('variation', '未指定')}
- 重点突出: {style_data.get('writing_rhythm', {}).get('emphasis_method', '未指定')}

### 常见套路
- 固定表达: {', '.join(style_data.get('common_patterns', {}).get('fixed_expressions', []))}
- 习惯用语: {', '.join(style_data.get('common_patterns', {}).get('habitual_phrases', []))}
- 修辞手法: {', '.join(style_data.get('common_patterns', {}).get('rhetorical_devices', []))}

## 转换要求
1. 保持原意不变
2. 严格按照上述风格特征进行转换
3. 保持文本的逻辑结构和完整性
4. 确保转换后的文本自然流畅

## 待转换文本
{text}"""
        
        return style_description
    
    async def convert(self, text: str, project_name: str) -> str:
        """
        根据风格模板转换文本
        
        Args:
            text: 输入文本
            project_name: 项目名称（风格模板）
            
        Returns:
            转换后的文本
        """
        if not text or not text.strip():
            raise ValueError("输入文本不能为空")
        
        # 加载风格配置
        style_data = self.load_style(project_name)
        
        # 构建 prompt
        prompt = self.build_prompt(text, style_data)
        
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
                                "content": "你是一位资深的文本风格转换专家，专门负责将文本转换为微信公众号时政评论类文章的风格。你的核心能力是：1) 完全保留原文的核心信息和观点；2) 精准模仿目标风格的语气、句式、用词、段落结构、叙述套路、情绪表达和修辞手法；3) 通过'仿写'而非'复制'的方式，学习风格示例后创作出全新但风格一致的句子；4) 确保输出文章清晰通顺，可直接发布到公众号。请严格按照用户提供的风格特征和转换要求执行。"
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        "temperature": 0.6,
                        "max_tokens": 4000
                    }
                )

                if response.status_code != 200:
                    raise Exception(f"DeepSeek API 错误: {response.text}")

                data = response.json()
                converted_text = data.get("choices", [{}])[0].get("message", {}).get("content", "")

                if not converted_text:
                    raise Exception("DeepSeek API 返回空结果")

                return converted_text.strip()

        except httpx.TimeoutException:
            raise Exception("请求超时，请稍后重试")
        except httpx.RequestError as e:
            raise Exception(f"网络请求错误: {str(e)}")
        except Exception as e:
            raise Exception(f"转换失败: {str(e)}")

