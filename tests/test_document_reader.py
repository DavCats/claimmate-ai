from io import BytesIO
from pathlib import Path

import pytest
from pypdf import PdfWriter

from document_reader import extract_text_from_file


class FakeUploadedFile:
    """模拟 Streamlit 上传的文件对象。"""

    def __init__(self, name, data):
        self.name = name
        self._data = data

    def getvalue(self):
        return self._data


def test_extract_txt_utf8_and_normalizes_full_width_characters():
    content = "申请人：张三，编号：ＡＢＣ１２３"
    uploaded_file = FakeUploadedFile(
        "sample.txt",
        content.encode("utf-8")
    )

    result = extract_text_from_file(uploaded_file)

    assert "张三" in result
    assert "ABC123" in result


def test_extract_txt_with_gb18030_encoding():
    content = "申请人：张三"
    uploaded_file = FakeUploadedFile(
        "sample.txt",
        content.encode("gb18030")
    )

    result = extract_text_from_file(uploaded_file)

    assert "张三" in result


def test_extract_txt_with_utf8_bom():
    content = "申请人：张三"
    uploaded_file = FakeUploadedFile(
        "sample.txt",
        content.encode("utf-8-sig")
    )

    result = extract_text_from_file(uploaded_file)

    assert "张三" in result
    assert not result.startswith("\ufeff")


def test_empty_txt_raises_value_error():
    uploaded_file = FakeUploadedFile("empty.txt", b"")

    with pytest.raises(ValueError, match="没有可读取的文字"):
        extract_text_from_file(uploaded_file)


def test_unsupported_file_type_raises_value_error():
    uploaded_file = FakeUploadedFile("sample.docx", b"test")

    with pytest.raises(ValueError, match="仅支持 TXT 和 PDF"):
        extract_text_from_file(uploaded_file)


def test_extract_pdf_text():
    project_root = Path(__file__).resolve().parents[1]
    pdf_path = project_root / "sample_medical_claim.pdf"

    uploaded_file = FakeUploadedFile(
        "sample_medical_claim.pdf",
        pdf_path.read_bytes()
    )

    result = extract_text_from_file(uploaded_file)

    assert result.strip()
    assert "张三" in result


def test_pdf_without_extractable_text_raises_value_error():
    writer = PdfWriter()
    writer.add_blank_page(width=100, height=100)

    pdf_buffer = BytesIO()
    writer.write(pdf_buffer)

    uploaded_file = FakeUploadedFile(
        "empty.pdf",
        pdf_buffer.getvalue()
    )

    with pytest.raises(ValueError, match="没有提取到 PDF 文字"):
        extract_text_from_file(uploaded_file)