# API 使用指南

## 快速开始

### 1. 提取风格（上传文件）

**接口：** `POST /extract_style?project={project_name}`

**功能：** 上传文件（docx/pdf/txt/图片），自动提取风格特征并保存

**示例（使用 curl）：**

```bash
# 上传 DOCX 文件
curl -X POST "http://localhost:8000/extract_style?project=academic_paper" \
  -F "file=@sample.docx"

# 上传 PDF 文件
curl -X POST "http://localhost:8000/extract_style?project=novel" \
  -F "file=@novel.pdf"

# 上传 TXT 文件
curl -X POST "http://localhost:8000/extract_style?project=blog" \
  -F "file=@blog.txt"

# 上传图片（自动 OCR）
curl -X POST "http://localhost:8000/extract_style?project=handwriting" \
  -F "file=@image.png"
```

**示例（使用 Python requests）：**

```python
import requests

# 上传文件提取风格
with open('sample.docx', 'rb') as f:
    response = requests.post(
        'http://localhost:8000/extract_style?project=my_project',
        files={'file': f}
    )
    print(response.json())
```

**响应示例：**

```json
{
  "message": "风格提取成功，已保存到项目 'my_project'",
  "project_name": "my_project",
  "style_data": {
    "word_features": {
      "common_vocabulary": ["词汇1", "词汇2"],
      "professional_terms": ["术语1"],
      "language_style": "正式、学术化",
      "formality": "正式"
    },
    "sentence_features": {
      "average_length": "长",
      "sentence_structure": "复杂句为主",
      "common_patterns": ["虽然...但是...", "不仅...而且..."]
    },
    ...
  }
}
```

### 2. 转换文本（使用风格模板）

**接口：** `POST /convert?style={project_name}`

**功能：** 根据已保存的风格模板转换文本

**示例（使用 curl）：**

```bash
curl -X POST "http://localhost:8000/convert?style=academic_paper" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "这是一个简单的句子，需要转换成学术风格。"
  }'
```

**示例（使用 Python requests）：**

```python
import requests

response = requests.post(
    'http://localhost:8000/convert?style=academic_paper',
    json={'text': '这是一个简单的句子，需要转换成学术风格。'}
)
print(response.json())
```

**响应示例：**

```json
{
  "converted_text": "本文旨在阐述一个相对简洁的表述，需要将其转换为符合学术规范的表达方式。"
}
```

### 3. 列出所有项目

**接口：** `GET /projects`

**示例：**

```bash
curl http://localhost:8000/projects
```

**响应：**

```json
{
  "projects": ["academic_paper", "novel", "blog", "handwriting"]
}
```

### 4. 获取项目风格配置

**接口：** `GET /style?project={project_name}`

**示例：**

```bash
curl "http://localhost:8000/style?project=academic_paper"
```

**响应：**

```json
{
  "project": "academic_paper",
  "style": {
    "word_features": {...},
    "sentence_features": {...},
    ...
  }
}
```

## 完整工作流程

1. **准备风格样本文件**：准备一个包含目标风格的文档（docx/pdf/txt）或图片

2. **提取风格**：
   ```bash
   curl -X POST "http://localhost:8000/extract_style?project=my_style" \
     -F "file=@sample.docx"
   ```

3. **查看所有项目**：
   ```bash
   curl http://localhost:8000/projects
   ```

4. **使用风格转换文本**：
   ```bash
   curl -X POST "http://localhost:8000/convert?style=my_style" \
     -H "Content-Type: application/json" \
     -d '{"text": "要转换的文本"}'
   ```

## 错误处理

### 常见错误

1. **项目不存在**（404）：
   ```json
   {
     "detail": "项目 'xxx' 的风格文件不存在，请先提取风格"
   }
   ```

2. **文件读取失败**（400）：
   ```json
   {
     "detail": "读取文件失败: ..."
   }
   ```

3. **缺少依赖库**（500）：
   ```json
   {
     "detail": "缺少必要的依赖库: python-docx 未安装..."
   }
   ```

4. **API Key 未配置**（500）：
   ```json
   {
     "detail": "DEEPSEEK_API_KEY 未配置，请在 .env 文件中设置"
   }
   ```

## 注意事项

1. **文件大小限制**：建议上传的文件不超过 10MB
2. **文本长度**：提取风格时会截取前 5000 字符进行分析
3. **OCR 支持**：图片 OCR 需要安装 pytesseract 或 cnocr
4. **项目名称**：项目名称不能包含 `/`、`\` 或 `..` 等特殊字符
5. **风格文件位置**：所有风格文件保存在 `backend/project_styles/{project_name}/style.json`

