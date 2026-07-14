import pytest
import os
import tempfile

from resume_cli.pdf_parser import PDFParser
from resume_cli.errors import PDFParserError


def test_parse_pdf_file_not_exists():
    with pytest.raises(PDFParserError, match="文件不存在"):
        PDFParser("non_existent_file.pdf")


def test_parse_pdf_not_pdf_file():
    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
        f.write(b"test content")
        temp_file = f.name
    
    try:
        with pytest.raises(PDFParserError, match="文件不是PDF格式"):
            PDFParser(temp_file)
    finally:
        os.unlink(temp_file)


def test_parse_pdf_empty_text():
    valid_pdf = b"""%PDF-1.4
1 0 obj
<<
/Type /Catalog
/Pages 2 0 R
>>
endobj
2 0 obj
<<
/Type /Pages
/Kids [3 0 R]
/Count 1
>>
endobj
3 0 obj
<<
/Type /Page
/Parent 2 0 R
/MediaBox [0 0 612 792]
>>
endobj
xref
0 4
0000000000 65535 f 
0000000009 00000 n 
0000000058 00000 n 
0000000115 00000 n 
trailer
<<
/Size 4
/Root 1 0 R
>>
startxref
199
%%EOF"""
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        f.write(valid_pdf)
        temp_file = f.name
    
    try:
        parser = PDFParser(temp_file)
        with pytest.raises(PDFParserError, match="PDF文本内容为空"):
            parser.extract_text()
    finally:
        os.unlink(temp_file)
