#!/usr/bin/env python3
"""
快速检查脚本 - 检查项目配置是否正确
"""
import sys
from pathlib import Path

def main():
    """检查项目配置"""
    print("=" * 50)
    print("项目配置检查")
    print("=" * 50)
    print()
    
    base_dir = Path(__file__).parent
    
    # 检查文件
    required_files = [
        "main.py",
        "style_extractor.py",
        "converters.py",
        "requirements.txt",
        "utils/file_loader.py",
        "utils/__init__.py",
    ]
    
    print("📁 检查必要文件...")
    all_ok = True
    for file in required_files:
        file_path = base_dir / file
        if file_path.exists():
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} - 文件不存在")
            all_ok = False
    
    print()
    
    # 检查目录
    print("📂 检查目录结构...")
    project_styles_dir = base_dir / "project_styles"
    if project_styles_dir.exists():
        print(f"   ✅ project_styles/")
    else:
        print(f"   ⚠️  project_styles/ - 将自动创建")
    
    print()
    
    # 检查依赖
    print("📦 检查 Python 依赖...")
    try:
        import fastapi
        print(f"   ✅ fastapi ({fastapi.__version__})")
    except ImportError:
        print("   ❌ fastapi - 未安装")
        all_ok = False
    
    try:
        import uvicorn
        print(f"   ✅ uvicorn")
    except ImportError:
        print("   ❌ uvicorn - 未安装")
        all_ok = False
    
    try:
        from utils.file_loader import FileLoader
        print("   ✅ utils.file_loader")
    except ImportError as e:
        print(f"   ❌ utils.file_loader - {e}")
        all_ok = False
    
    try:
        from style_extractor import StyleExtractor
        print("   ✅ style_extractor")
    except ImportError as e:
        print(f"   ❌ style_extractor - {e}")
        all_ok = False
    
    try:
        from converters import TextConverter
        print("   ✅ converters")
    except ImportError as e:
        print(f"   ❌ converters - {e}")
        all_ok = False
    
    print()
    
    # 检查环境变量
    print("🔑 检查环境变量...")
    env_file = base_dir / ".env"
    if env_file.exists():
        print("   ✅ .env 文件存在")
        from dotenv import load_dotenv
        import os
        load_dotenv()
        api_key = os.getenv("DEEPSEEK_API_KEY")
        if api_key and api_key != "your_deepseek_api_key_here":
            print("   ✅ DEEPSEEK_API_KEY 已配置")
        else:
            print("   ⚠️  DEEPSEEK_API_KEY 未配置或使用默认值")
    else:
        print("   ⚠️  .env 文件不存在（请复制 env.example 为 .env）")
    
    print()
    print("=" * 50)
    if all_ok:
        print("✅ 基本检查通过")
        print("\n启动服务:")
        print("   python start.py")
        print("   或")
        print("   python main.py")
    else:
        print("❌ 发现问题，请先修复")
        print("\n安装依赖:")
        print("   pip install -r requirements.txt")
    print("=" * 50)

if __name__ == "__main__":
    main()

