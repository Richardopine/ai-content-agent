# Git 设置和上传指南

## 📋 准备工作

### 1. 初始化 Git 仓库

在项目根目录运行：

```bash
# 初始化 Git 仓库
git init

# 添加远程仓库
git remote add origin https://github.com/Richardopine/ai-content-agent.git
```

### 2. 检查 .gitignore

已创建根目录的 `.gitignore` 文件，确保以下内容被忽略：
- ✅ `.env` 文件（包含敏感 API Key）
- ✅ `venv/` 和 `node_modules/` 目录
- ✅ `__pycache__/` 和编译文件
- ✅ IDE 配置文件
- ✅ 系统文件（.DS_Store, Thumbs.db 等）

### 3. 检查要提交的文件

运行以下命令查看将要提交的文件：

```bash
git status
```

确保以下文件**被包含**：
- ✅ `README.md`
- ✅ `backend/requirements.txt`
- ✅ `backend/env.example`（示例文件，不包含真实 API Key）
- ✅ `frontend/package.json`
- ✅ 所有源代码文件（.py, .jsx, .css 等）

确保以下文件**被忽略**：
- ❌ `backend/.env`（包含真实 API Key）
- ❌ `backend/venv/`
- ❌ `node_modules/`
- ❌ `__pycache__/`

## 🚀 上传步骤

### 步骤 1: 添加文件

```bash
# 添加所有文件（.gitignore 会自动过滤）
git add .

# 或者分步添加
git add README.md
git add .gitignore
git add .gitattributes
git add backend/
git add frontend/
```

### 步骤 2: 提交更改

```bash
git commit -m "Initial commit: AI Content Agent - 多风格文本转换系统"
```

### 步骤 3: 推送到 GitHub

```bash
# 如果这是第一次推送
git branch -M main
git push -u origin main

# 如果远程仓库已有内容，可能需要先拉取
git pull origin main --allow-unrelated-histories
git push -u origin main
```

## ⚠️ 重要注意事项

### 1. 确保 .env 文件被忽略

在推送前，请确认 `.env` 文件不会被提交：

```bash
# 检查 .env 是否被忽略
git check-ignore backend/.env
# 应该输出: backend/.env

# 如果输出了，说明已被忽略 ✅
# 如果没有输出，需要检查 .gitignore
```

### 2. 如果 .env 已经被提交

如果不小心提交了 `.env` 文件，需要：

```bash
# 从 Git 历史中删除（但保留本地文件）
git rm --cached backend/.env

# 提交这个删除操作
git commit -m "Remove .env from repository"

# 推送到远程
git push origin main
```

### 3. 更新 API Key

如果 API Key 已经泄露，请：
1. 立即在 DeepSeek Platform 上重新生成新的 API Key
2. 更新本地的 `.env` 文件
3. 从 Git 历史中删除旧的 `.env`（见上面步骤）

## 📝 推荐的提交信息格式

```bash
# 初始提交
git commit -m "Initial commit: AI Content Agent project"

# 功能更新
git commit -m "feat: add style extraction feature"

# Bug 修复
git commit -m "fix: fix file upload error handling"

# 文档更新
git commit -m "docs: update README with setup instructions"
```

## 🔍 验证上传

上传后，访问 GitHub 仓库检查：

1. ✅ 确认 `.env` 文件**不在**仓库中
2. ✅ 确认 `venv/` 和 `node_modules/` **不在**仓库中
3. ✅ 确认所有源代码文件都已上传
4. ✅ 确认 `README.md` 显示正常
5. ✅ 确认 `requirements.txt` 和 `package.json` 存在

## 🛠️ 后续维护

### 日常开发流程

```bash
# 1. 查看更改
git status

# 2. 添加更改
git add .

# 3. 提交
git commit -m "描述你的更改"

# 4. 推送
git push origin main
```

### 忽略新文件

如果添加了新文件但不想提交，可以：

```bash
# 添加到 .gitignore
echo "新文件名" >> .gitignore

# 如果已经添加，需要移除
git rm --cached 新文件名
```

## 📚 有用的 Git 命令

```bash
# 查看被忽略的文件
git status --ignored

# 查看 .gitignore 规则
cat .gitignore

# 查看远程仓库
git remote -v

# 查看提交历史
git log --oneline

# 撤销最后一次提交（保留更改）
git reset --soft HEAD~1
```

## ✅ 检查清单

上传前请确认：

- [ ] `.env` 文件已添加到 `.gitignore`
- [ ] `venv/` 目录已添加到 `.gitignore`
- [ ] `node_modules/` 已添加到 `.gitignore`
- [ ] `__pycache__/` 已添加到 `.gitignore`
- [ ] `README.md` 已更新
- [ ] `requirements.txt` 和 `package.json` 存在
- [ ] `env.example` 存在（不包含真实 API Key）
- [ ] 所有源代码文件完整

完成以上检查后，就可以安全地上传到 GitHub 了！🎉

