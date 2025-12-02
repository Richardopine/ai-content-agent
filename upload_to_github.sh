#!/bin/bash
# Linux/Mac Shell 脚本 - 上传到 GitHub

echo "========================================"
echo "AI Content Agent - GitHub 上传脚本"
echo "========================================"
echo

# 检查 Git 是否安装
if ! command -v git &> /dev/null; then
    echo "[错误] Git 未安装，请先安装 Git"
    exit 1
fi

echo "[1/5] 检查 .gitignore 配置..."
if [ ! -f .gitignore ]; then
    echo "[错误] .gitignore 文件不存在"
    exit 1
fi
echo "[OK] .gitignore 文件存在"

echo
echo "[2/5] 检查敏感文件是否被忽略..."
if git check-ignore backend/.env > /dev/null 2>&1; then
    echo "[OK] backend/.env 已被正确忽略"
else
    echo "[警告] backend/.env 未被忽略，请检查 .gitignore"
fi

if git check-ignore backend/venv > /dev/null 2>&1; then
    echo "[OK] backend/venv 已被正确忽略"
else
    echo "[警告] backend/venv 未被忽略"
fi

echo
echo "[3/5] 添加文件到 Git..."
git add .
if [ $? -ne 0 ]; then
    echo "[错误] 添加文件失败"
    exit 1
fi
echo "[OK] 文件已添加"

echo
echo "[4/5] 查看将要提交的文件..."
git status --short
echo
read -p "确认提交这些文件? (Y/N): " confirm
if [[ ! $confirm =~ ^[Yy]$ ]]; then
    echo "已取消"
    exit 0
fi

echo
echo "[5/5] 提交并推送..."
git commit -m "Initial commit: AI Content Agent - 多风格文本转换系统"
if [ $? -ne 0 ]; then
    echo "[错误] 提交失败"
    exit 1
fi

git branch -M main
git push -u origin main
if [ $? -ne 0 ]; then
    echo "[错误] 推送失败，请检查网络连接和权限"
    echo
    echo "如果远程仓库已有内容，请运行:"
    echo "  git pull origin main --allow-unrelated-histories"
    echo "  git push -u origin main"
    exit 1
else
    echo
    echo "========================================"
    echo "[成功] 代码已上传到 GitHub!"
    echo "========================================"
    echo
    echo "访问: https://github.com/Richardopine/ai-content-agent"
fi

