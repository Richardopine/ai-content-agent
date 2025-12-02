# AI Content Agent - 多风格文本转换系统

一个基于 React + FastAPI 的全栈文本风格转换系统，支持从文档中提取写作风格，并按照指定风格转换文本。

## ✨ 功能特性

- 🎨 **多项目风格支持** - 支持创建多个项目，每个项目有独立的风格配置
- 📄 **多格式文件支持** - 支持上传 docx、pdf、txt 文件自动提取风格
- 🖼️ **图片 OCR 识别** - 支持图片文件自动 OCR 提取文本内容
- 🎯 **风格模板转换** - 根据已保存的风格模板转换文本
- 🤖 **DeepSeek AI 集成** - 使用 DeepSeek API 进行风格分析和转换
- 🚀 **现代化技术栈** - React + Vite 前端，FastAPI 后端

## 📁 项目结构

```
.
├── frontend/          # React + Vite 前端项目
│   ├── src/
│   │   ├── pages/
│   │   │   ├── ExtractStylePage.jsx    # 上传风格页面
│   │   │   └── ConvertPage.jsx         # 文风转写页面
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
└── backend/           # FastAPI 后端项目
    ├── main.py                    # FastAPI 主文件
    ├── style_extractor.py         # 风格提取器
    ├── converters.py               # 文本转换器
    ├── utils/
    │   └── file_loader.py         # 文件加载器
    ├── project_styles/            # 风格配置目录
    │   └── {project_name}/
    │       └── style.json
    ├── requirements.txt
    └── env.example
```

## 🚀 快速开始

### 前置要求

- Python 3.8+
- Node.js 16+
- DeepSeek API Key（从 [DeepSeek Platform](https://platform.deepseek.com/) 获取）

### 后端设置

1. **进入后端目录**
   ```bash
   cd backend
   ```

2. **创建虚拟环境（推荐）**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

4. **配置环境变量**
   ```bash
   # Windows PowerShell
   Copy-Item env.example .env
   
   # Linux/Mac
   cp env.example .env
   ```
   
   编辑 `.env` 文件，填入你的 DeepSeek API Key：
   ```
   DEEPSEEK_API_KEY=your_deepseek_api_key_here
   ```

5. **启动服务**
   ```bash
   python start.py
   # 或
   python main.py
   ```
   
   后端服务将在 `http://localhost:8000` 启动

### 前端设置

1. **进入前端目录**
   ```bash
   cd frontend
   ```

2. **安装依赖**
   ```bash
   npm install
   # 或
   yarn install
   # 或
   pnpm install
   ```

3. **启动开发服务器**
   ```bash
   npm run dev
   ```
   
   前端应用将在 `http://localhost:3000` 启动

## 📖 使用指南

### 1. 提取风格

1. 访问 `http://localhost:3000/extract-style`
2. 输入项目名称（如：niutanqin）
3. 上传包含目标风格的文件（docx/pdf/txt/图片）
4. 系统自动提取风格特征并保存到 `backend/project_styles/{project_name}/style.json`

### 2. 转换文本

1. 访问 `http://localhost:3000/convert`
2. 选择已保存的风格模板
3. 输入要转换的文本
4. 点击转换，获得符合该风格的文本

## 🔌 API 接口

### 获取风格列表
```bash
GET /styles
# 返回: {"styles": ["project1", "project2", ...]}
```

### 上传文件提取风格
```bash
POST /extract_style?project={project_name}
Content-Type: multipart/form-data
Body: file={file}
```

### 转换文本
```bash
POST /convert?style={project_name}
Content-Type: application/json
Body: {"text": "要转换的文本"}
```

### 获取风格配置
```bash
GET /style?project={project_name}
```

详细 API 文档请查看 [backend/API_USAGE.md](backend/API_USAGE.md)

## 🛠️ 技术栈

### 前端
- React 18
- Vite 5
- React Router 6
- 现代 CSS

### 后端
- FastAPI
- httpx (异步 HTTP 客户端)
- python-docx (DOCX 文件读取)
- PyPDF2 (PDF 文件读取)
- Pillow (图片处理)
- cnocr (中文 OCR，推荐)
- python-dotenv (环境变量管理)
- Pydantic (数据验证)

## 📝 开发说明

### 调试工具

```bash
# 运行配置检查
cd backend
python check.py

# 运行调试脚本
python debug.py
```

### 项目配置

- 风格文件保存在 `backend/project_styles/{project_name}/style.json`
- 环境变量配置在 `backend/.env`
- 前端 API 代理配置在 `frontend/vite.config.js`

## ⚠️ 注意事项

1. **API Key 安全**: 不要将 `.env` 文件提交到 Git
2. **文件大小**: 建议上传的文件不超过 10MB
3. **OCR 功能**: 需要安装 `cnocr` 或 `pytesseract`（推荐 cnocr）
4. **项目名称**: 不能包含 `/`、`\` 或 `..` 等特殊字符

## 🐛 故障排除

### 依赖安装失败
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### OCR 功能不可用
```bash
pip install cnocr
```

### 端口被占用
修改 `backend/main.py` 和 `frontend/vite.config.js` 中的端口配置

### 前端无法连接后端
1. 确保后端服务已启动
2. 检查 `frontend/vite.config.js` 中的代理配置
3. 检查浏览器控制台的错误信息

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题，请提交 Issue 或联系项目维护者。

---

**注意**: 使用前请确保已配置 DeepSeek API Key，并遵守相关 API 使用条款。
