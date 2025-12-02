from fastapi import FastAPI, HTTPException, UploadFile, File, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import tempfile
from pathlib import Path
from dotenv import load_dotenv 

from utils.file_loader import FileLoader
from style_extractor import StyleExtractor
from converters import TextConverter

load_dotenv()

app = FastAPI(title="多风格文本转换 API")

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 初始化组件
style_extractor = StyleExtractor()
text_converter = TextConverter()
file_loader = FileLoader()


class TextRequest(BaseModel):
    text: str


class TextResponse(BaseModel):
    converted_text: str


class StyleExtractResponse(BaseModel):
    message: str
    project_name: str
    style_data: dict


class ProjectListResponse(BaseModel):
    projects: list


class StylesListResponse(BaseModel):
    styles: list


@app.get("/")
async def root():
    return {
        "message": "多风格文本转换 API",
        "endpoints": {
            "extract_style": "POST /extract_style?project=xxx - 上传文件提取风格",
            "convert": "POST /convert?style=xxx - 根据风格转换文本",
            "list_projects": "GET /projects - 列出所有项目",
            "list_styles": "GET /styles - 列出所有风格项目名",
            "get_style": "GET /style?project=xxx - 获取项目风格配置"
        }
    }


@app.get("/projects", response_model=ProjectListResponse)
async def list_projects():
    """列出所有已创建的项目"""
    try:
        projects = style_extractor.list_projects()
        return ProjectListResponse(projects=projects)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/styles", response_model=StylesListResponse)
async def list_styles():
    """
    列出所有已生成的风格项目名列表
    扫描 backend/project_styles 目录，返回所有包含 style.json 的项目名
    """
    try:
        styles = style_extractor.list_projects()
        return StylesListResponse(styles=styles)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/style")
async def get_style(project: str = Query(..., description="项目名称")):
    """获取指定项目的风格配置"""
    try:
        style_data = style_extractor.get_style(project)
        return {
            "project": project,
            "style": style_data
        }
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/extract_style", response_model=StyleExtractResponse)
async def extract_style(
    project: str = Query(..., description="项目名称"),
    file: UploadFile = File(..., description="上传的文件（支持 docx/pdf/txt/图片）")
):
    """
    上传文件，提取风格特征并保存
    
    - 支持的文件格式：docx, pdf, txt, jpg, png, gif, bmp
    - 自动识别文件类型并读取内容
    - 图片文件会自动进行 OCR 识别
    - 提取的风格会保存到 project_styles/{project}/style.json
    """
    if not project or not project.strip():
        raise HTTPException(status_code=400, detail="项目名称不能为空")
    
    # 验证项目名称（防止路径遍历）
    if '/' in project or '\\' in project or '..' in project:
        raise HTTPException(status_code=400, detail="项目名称包含非法字符")
    
    # 保存上传的文件到临时目录
    temp_file_path = None
    try:
        # 创建临时文件
        suffix = Path(file.filename).suffix if file.filename else ""
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            content = await file.read()
            temp_file.write(content)
            temp_file_path = temp_file.name
        
        # 读取文件内容
        try:
            text_content = file_loader.load_file(temp_file_path)
        except ImportError as e:
            raise HTTPException(
                status_code=500,
                detail=f"缺少必要的依赖库: {str(e)}。请安装: pip install python-docx PyPDF2 pillow pytesseract 或 cnocr"
            )
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"读取文件失败: {str(e)}")
        
        if not text_content or not text_content.strip():
            raise HTTPException(status_code=400, detail="文件内容为空，无法提取风格")
        
        # 提取风格
        try:
            style_data = await style_extractor.extract_style(text_content, project)
            return StyleExtractResponse(
                message=f"风格提取成功，已保存到项目 '{project}'",
                project_name=project,
                style_data=style_data
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"提取风格失败: {str(e)}")
    
    finally:
        # 清理临时文件
        if temp_file_path and os.path.exists(temp_file_path):
            try:
                os.unlink(temp_file_path)
            except Exception:
                pass  # 忽略清理错误


@app.post("/convert", response_model=TextResponse)
async def convert_text(
    request: TextRequest,
    style: str = Query(..., description="项目名称（风格模板）")
):
    """
    根据指定的风格模板转换文本
    
    - style 参数指定要使用的项目风格
    - 如果项目不存在，会返回 404 错误
    """
    if not request.text or not request.text.strip():
        raise HTTPException(status_code=400, detail="输入文本不能为空")
    
    if not style or not style.strip():
        raise HTTPException(status_code=400, detail="风格参数不能为空")
    
    try:
        converted_text = await text_converter.convert(request.text, style)
        return TextResponse(converted_text=converted_text)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
