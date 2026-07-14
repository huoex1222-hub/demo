import os
import PyPDF2

from .errors import PDFParserError


class PDFParser:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self._validate_file()

    def _validate_file(self):
        if not os.path.exists(self.file_path):
            raise PDFParserError(f"文件不存在: {self.file_path}")

        if not self.file_path.lower().endswith(".pdf"):
            raise PDFParserError(f"文件不是PDF格式: {self.file_path}")

        if not os.path.isfile(self.file_path):
            raise PDFParserError(f"路径不是有效文件: {self.file_path}")

    def extract_text(self) -> str:
        try:
            with open(self.file_path, "rb") as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            raise PDFParserError(f"无法读取PDF文件: {str(e)}")

        text = text.strip()
        if not text:
            raise PDFParserError("PDF文本内容为空")

        return text


def parse_pdf(file_path: str) -> str:
    parser = PDFParser(file_path)
    return parser.extract_text()
