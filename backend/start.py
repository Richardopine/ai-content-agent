#!/usr/bin/env python3
"""
启动脚本 - 检查环境并启动 FastAPI 服务
"""
import sys
import os
from pathlib import Path

def check_dependencies():
    """检查必要的依赖是否已安装"""
    required_modules = [
        'fastapi',
        'uvicorn',
        'httpx',
        'dotenv',
        'pydantic',
    ]
    
    missing = []
    for module in required_modules:
        try:
            if module == 'dotenv':
                __import__('dotenv')
            elif module == 'pydantic':
                __import__('pydantic')
            else:
                __import__(module)
        except ImportError:
            missing.append(module)
    
    if missing:
        print("❌ 缺少以下依赖模块:")
        for m in missing:
            print(f"   - {m}")
        print("\n请运行以下命令安装依赖:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ 核心依赖检查通过")
    return True

def check_optional_dependencies():
    """检查可选依赖"""
    optional = {
        'docx': 'python-docx',
        'PyPDF2': 'PyPDF2',
        'PIL': 'Pillow',
        'cnocr': 'cnocr',
    }
    
    missing = []
    for module, package in optional.items():
        try:
            if module == 'PIL':
                __import__('PIL')
            else:
                __import__(module)
        except ImportError:
            missing.append(package)
    
    if missing:
        print("⚠️  缺少以下可选依赖（某些功能可能不可用）:")
        for pkg in missing:
            print(f"   - {pkg}")
        print("\n如需完整功能，请运行:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ 可选依赖检查通过")
    return True

def check_env():
    """检查环境变量配置"""
    env_file = Path(__file__).parent / '.env'
    if not env_file.exists():
        print("⚠️  未找到 .env 文件")
        print("   请复制 env.example 为 .env 并填入 DEEPSEEK_API_KEY")
        return False
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key or api_key == "your_deepseek_api_key_here":
        print("⚠️  DEEPSEEK_API_KEY 未配置或使用默认值")
        print("   请在 .env 文件中设置正确的 API Key")
        return False
    
    print("✅ 环境变量检查通过")
    return True

def check_directories():
    """检查必要的目录"""
    base_dir = Path(__file__).parent
    project_styles_dir = base_dir / "project_styles"
    
    if not project_styles_dir.exists():
        project_styles_dir.mkdir(exist_ok=True)
        print("✅ 创建 project_styles 目录")
    
    print("✅ 目录结构检查通过")
    return True

def main():
    """主函数"""
    print("=" * 50)
    print("FastAPI 服务启动检查")
    print("=" * 50)
    print()
    
    # 检查依赖
    if not check_dependencies():
        sys.exit(1)
    
    print()
    check_optional_dependencies()
    print()
    
    # 检查环境变量
    check_env()
    print()
    
    # 检查目录
    check_directories()
    print()
    
    print("=" * 50)
    print("✅ 所有检查通过，启动服务...")
    print("=" * 50)
    print()
    
    # 启动服务
    import uvicorn
    from main import app
    
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    main()

