"""
文件加载器模块
支持读取 docx、pdf、txt 文件，以及对图片进行 OCR 识别
"""
import os
import mimetypes
from typing import Optional
from pathlib import Path

try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

OCR_AVAILABLE = False
OCR_ENGINE = None

try:
    from PIL import Image
    import pytesseract
    OCR_AVAILABLE = True
    OCR_ENGINE = "pytesseract"
except ImportError:
    try:
        import cnocr
        OCR_AVAILABLE = True
        OCR_ENGINE = "cnocr"
    except ImportError:
        OCR_AVAILABLE = False
        OCR_ENGINE = None


class FileLoader:
    """文件加载器类，支持多种文件格式"""
    
    @staticmethod
    def detect_file_type(file_path: str) -> str:
        """检测文件类型"""
        mime_type, _ = mimetypes.guess_type(file_path)
        if mime_type:
            return mime_type
        
        ext = Path(file_path).suffix.lower()
        ext_map = {
            '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            '.pdf': 'application/pdf',
            '.txt': 'text/plain',
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.bmp': 'image/bmp',
        }
        return ext_map.get(ext, 'application/octet-stream')
    
    @staticmethod
    def load_docx(file_path: str) -> str:
        """读取 DOCX 文件"""
        if not DOCX_AVAILABLE:
            raise ImportError("python-docx 未安装，请运行: pip install python-docx")
        
        try:
            doc = Document(file_path)
            text_parts = []
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text_parts.append(paragraph.text)
            return '\n'.join(text_parts)
        except Exception as e:
            raise Exception(f"读取 DOCX 文件失败: {str(e)}")
    
    @staticmethod
    def load_pdf(file_path: str) -> str:
        """读取 PDF 文件"""
        if not PDF_AVAILABLE:
            raise ImportError("PyPDF2 未安装，请运行: pip install PyPDF2")
        
        try:
            text_parts = []
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text = page.extract_text()
                    if text.strip():
                        text_parts.append(text)
            return '\n'.join(text_parts)
        except Exception as e:
            raise Exception(f"读取 PDF 文件失败: {str(e)}")
    
    @staticmethod
    def load_txt(file_path: str) -> str:
        """读取 TXT 文件"""
        try:
            # 尝试多种编码
            encodings = ['utf-8', 'gbk', 'gb2312', 'latin-1']
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as file:
                        return file.read()
                except UnicodeDecodeError:
                    continue
            raise Exception("无法识别文件编码")
        except Exception as e:
            raise Exception(f"读取 TXT 文件失败: {str(e)}")
    
    @staticmethod
    def load_image_ocr(file_path: str) -> str:
        """对图片进行 OCR 识别"""
        if not OCR_AVAILABLE:
            raise ImportError("OCR 库未安装，请安装 pytesseract 或 cnocr")
        
        # 优先尝试使用 pytesseract
        if OCR_ENGINE == "pytesseract":
            try:
                from PIL import Image
                import pytesseract
                image = Image.open(file_path)
                text = pytesseract.image_to_string(image, lang='chi_sim+eng')
                if text.strip():
                    return text.strip()
            except Exception:
                pass  # pytesseract 失败，继续尝试 cnocr
        
        # 尝试使用 cnocr
        if OCR_ENGINE == "cnocr" or OCR_ENGINE == "pytesseract":
            try:
                import cnocr
                ocr = cnocr.CnOcr()
                result = ocr.ocr(file_path)
                
                # 处理 cnocr 返回结果
                text_parts = []
                if isinstance(result, list):
                    for item in result:
                        if isinstance(item, dict):
                            # 新版本 cnocr 返回字典，包含 'text' 字段
                            text_parts.append(item.get('text', ''))
                        elif isinstance(item, (list, tuple)):
                            # 旧版本可能返回列表，第一个元素是文本
                            if len(item) > 0:
                                text_parts.append(str(item[0]))
                        else:
                            text_parts.append(str(item))
                
                text = '\n'.join(text_parts).strip()
                if text:
                    return text
            except Exception as e:
                if OCR_ENGINE == "cnocr":
                    raise Exception(f"cnocr OCR 识别失败: {str(e)}")
        
        raise Exception("所有 OCR 方法都失败，请检查 OCR 库是否正确安装。建议安装: pip install cnocr")
                

    
    @staticmethod
    def load_file(file_path: str) -> str:
        """
        自动识别文件类型并加载内容
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件内容的纯文本字符串
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        file_type = FileLoader.detect_file_type(file_path)
        
        if 'wordprocessingml' in file_type or file_path.endswith('.docx'):
            return FileLoader.load_docx(file_path)
        elif file_type == 'application/pdf' or file_path.endswith('.pdf'):
            return FileLoader.load_pdf(file_path)
        elif file_type == 'text/plain' or file_path.endswith('.txt'):
            return FileLoader.load_txt(file_path)
        elif file_type.startswith('image/'):
            return FileLoader.load_image_ocr(file_path)
        else:
            raise ValueError(f"不支持的文件类型: {file_type}")


def load_file_content(file_path: str) -> str:
    """便捷函数：加载文件内容"""
    return FileLoader.load_file(file_path)

