@echo off
REM Windows 批处理脚本 - 上传到 GitHub
echo ========================================
echo AI Content Agent - GitHub 上传脚本
echo ========================================
echo.

REM 检查 Git 是否安装
git --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Git 未安装，请先安装 Git
    pause
    exit /b 1
)

echo [1/5] 检查 .gitignore 配置...
if not exist .gitignore (
    echo [错误] .gitignore 文件不存在
    pause
    exit /b 1
)
echo [OK] .gitignore 文件存在

echo.
echo [2/5] 检查敏感文件是否被忽略...
git check-ignore backend/.env >nul 2>&1
if errorlevel 1 (
    echo [警告] backend/.env 未被忽略，请检查 .gitignore
) else (
    echo [OK] backend/.env 已被正确忽略
)

git check-ignore backend/venv >nul 2>&1
if errorlevel 1 (
    echo [警告] backend/venv 未被忽略
) else (
    echo [OK] backend/venv 已被正确忽略
)

echo.
echo [3/5] 添加文件到 Git...
git add .
if errorlevel 1 (
    echo [错误] 添加文件失败
    pause
    exit /b 1
)
echo [OK] 文件已添加

echo.
echo [4/5] 查看将要提交的文件...
git status --short
echo.
set /p confirm="确认提交这些文件? (Y/N): "
if /i not "%confirm%"=="Y" (
    echo 已取消
    pause
    exit /b 0
)

echo.
echo [5/5] 提交并推送...
git commit -m "Initial commit: AI Content Agent - 多风格文本转换系统"
if errorlevel 1 (
    echo [错误] 提交失败
    pause
    exit /b 1
)

git branch -M main
git push -u origin main
if errorlevel 1 (
    echo [错误] 推送失败，请检查网络连接和权限
    echo.
    echo 如果远程仓库已有内容，请运行:
    echo   git pull origin main --allow-unrelated-histories
    echo   git push -u origin main
) else (
    echo.
    echo ========================================
    echo [成功] 代码已上传到 GitHub!
    echo ========================================
    echo.
    echo 访问: https://github.com/Richardopine/ai-content-agent
)

pause

