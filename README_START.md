# 快速启动指南

## 一键启动步骤

### 1. 后端启动

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
# Windows PowerShell:
Copy-Item env.example .env

# Linux/Mac:
cp env.example .env

# 编辑 .env 文件，填入你的 DeepSeek API Key
# DEEPSEEK_API_KEY=your_api_key_here

# 检查配置（可选）
python check.py

# 启动服务
python start.py
# 或
python main.py
```

后端服务将在 `http://localhost:8000` 启动

### 2. 前端启动

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端应用将在 `http://localhost:3000` 启动

## 功能检查清单

### ✅ 后端功能

- [x] FastAPI 服务启动
- [x] 文件上传（docx/pdf/txt/图片）
- [x] OCR 图片识别（需要安装 cnocr）
- [x] 风格提取并保存到 `project_styles/{project}/style.json`
- [x] 文本风格转换
- [x] API 接口：`/extract_style`, `/convert`, `/styles`, `/projects`

### ✅ 前端功能

- [x] 上传风格文件页面
- [x] 文风转写页面
- [x] 自动获取风格列表
- [x] API 代理配置（`/api` → `http://localhost:8000`）

## 常见问题

### 1. 依赖安装失败

```bash
# 升级 pip
python -m pip install --upgrade pip

# 重新安装依赖
pip install -r requirements.txt
```

### 2. OCR 功能不可用

```bash
# 安装 cnocr（推荐）
pip install cnocr

# 或安装 pytesseract（需要系统安装 Tesseract OCR）
pip install pytesseract
```

### 3. 端口被占用

修改端口：
- 后端：编辑 `backend/main.py`，修改 `uvicorn.run(app, host="0.0.0.0", port=8000)`
- 前端：编辑 `frontend/vite.config.js`，修改 `port: 3000`

### 4. API Key 未配置

1. 复制 `backend/env.example` 为 `backend/.env`
2. 编辑 `.env` 文件
3. 填入你的 DeepSeek API Key

### 5. 前端无法连接后端

1. 确保后端服务已启动（`http://localhost:8000`）
2. 检查 `frontend/vite.config.js` 中的代理配置
3. 检查浏览器控制台的错误信息

## 项目结构

```
.
├── backend/
│   ├── main.py              # FastAPI 主文件
│   ├── style_extractor.py   # 风格提取器
│   ├── converters.py        # 文本转换器
│   ├── start.py             # 启动脚本（带检查）
│   ├── check.py             # 配置检查脚本
│   ├── requirements.txt     # Python 依赖
│   ├── .env                 # 环境变量（需创建）
│   ├── utils/
│   │   └── file_loader.py   # 文件加载器
│   └── project_styles/      # 风格配置目录
│       └── {project_name}/
│           └── style.json
│
└── frontend/
    ├── src/
    │   ├── App.jsx          # 主应用
    │   └── pages/
    │       ├── ExtractStylePage.jsx
    │       └── ConvertPage.jsx
    ├── package.json
    └── vite.config.js
```

## API 接口

- `GET /` - API 信息
- `GET /styles` - 获取所有风格项目列表
- `GET /projects` - 获取所有项目列表（同 /styles）
- `GET /style?project=xxx` - 获取指定项目的风格配置
- `POST /extract_style?project=xxx` - 上传文件提取风格
- `POST /convert?style=xxx` - 根据风格转换文本

## 使用流程

1. **提取风格**：
   - 访问 `http://localhost:3000/extract-style`
   - 输入项目名称（如：niutanqin）
   - 上传包含目标风格的文件
   - 系统自动提取并保存风格

2. **转换文本**：
   - 访问 `http://localhost:3000/convert`
   - 选择风格模板
   - 输入要转换的文本
   - 点击转换，获得结果

## 技术支持

如遇问题，请检查：
1. Python 版本（建议 3.8+）
2. Node.js 版本（建议 16+）
3. 依赖是否完整安装
4. 环境变量是否正确配置

