# 快速修复指南

## 🐛 发现的问题

### 1. ✅ 已修复：临时文件变量未初始化
**位置**: `backend/main.py` 的 `extract_style` 函数
**问题**: `temp_file_path` 在 finally 块中使用，但可能未定义
**修复**: 在 try 块外初始化 `temp_file_path = None`

### 2. ⚠️ 需要安装依赖
**问题**: Python 依赖包未安装
**解决**: 
```bash
cd backend
pip install -r requirements.txt
```

### 3. ⚠️ 需要配置环境变量
**问题**: `.env` 文件不存在或未配置
**解决**:
```bash
# Windows PowerShell
Copy-Item env.example .env

# Linux/Mac
cp env.example .env

# 然后编辑 .env，填入 DEEPSEEK_API_KEY=your_api_key_here
```

## 🚀 一键修复命令

### Windows PowerShell
```powershell
cd backend

# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置环境变量
Copy-Item env.example .env
# 然后编辑 .env 文件，填入你的 API Key

# 3. 运行调试检查
python debug.py

# 4. 启动服务
python start.py
```

### Linux/Mac
```bash
cd backend

# 1. 安装依赖
pip install -r requirements.txt

# 2. 配置环境变量
cp env.example .env
# 然后编辑 .env 文件，填入你的 API Key

# 3. 运行调试检查
python debug.py

# 4. 启动服务
python start.py
```

## ✅ 验证步骤

1. **检查依赖安装**
   ```bash
   python debug.py
   ```
   应该看到所有 ✅ 标记

2. **检查服务启动**
   ```bash
   python start.py
   ```
   应该看到 "✅ 所有检查通过，启动服务..."

3. **测试 API**
   打开浏览器访问: `http://localhost:8000`
   应该看到 API 信息

## 📝 常见问题

### Q: ModuleNotFoundError
**A**: 运行 `pip install -r requirements.txt`

### Q: DEEPSEEK_API_KEY 未配置
**A**: 创建 `.env` 文件并填入 API Key

### Q: OCR 功能不可用
**A**: 安装 `pip install cnocr`

### Q: 文件上传失败
**A**: 检查文件格式和大小，确保依赖已安装

## 🎯 下一步

1. ✅ 代码 bug 已修复
2. ⚠️ 安装依赖: `pip install -r requirements.txt`
3. ⚠️ 配置环境: 创建 `.env` 文件
4. ✅ 运行调试: `python debug.py`
5. ✅ 启动服务: `python start.py`

