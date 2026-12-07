
from io import BytesIO
from pypdf import PdfReader
import unicodedata


def extract_text_from_file(uploaded_file):
    """
    读取上传的 TXT 或 PDF 文件并提取文字。

    参数：
        uploaded_file：Streamlit 上传的文件对象

    返回：
        提取出的文本内容
    """

    file_name = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    # 处理 TXT 文件
    if file_name.endswith(".txt"):

        try:
            text = file_bytes.decode("utf-8-sig")
        except UnicodeDecodeError:
            try:
                text = file_bytes.decode("gb18030")
            except UnicodeDecodeError:
                raise ValueError("TXT 文件编码无法识别。")

        if not text.strip():
            raise ValueError("TXT 文件没有可读取的文字。")

        return unicodedata.normalize("NFKC", text)

    # 处理 PDF 文件
    elif file_name.endswith(".pdf"):

        try:
            reader = PdfReader(BytesIO(file_bytes))

            # 检查 PDF 是否加密
            if reader.is_encrypted:
                raise ValueError("PDF 文件已加密，暂时无法读取。")

            page_texts = []

            for page in reader.pages:
                page_text = page.extract_text() or ""
                page_texts.append(page_text)

            text = "\n".join(page_texts)

            if not text.strip():
                raise ValueError(
                    "没有提取到 PDF 文字。"
                    "文件可能是扫描件，后续需要接入 OCR。"
                )

            return unicodedata.normalize("NFKC", text)

        except ValueError:
            raise

        except Exception as error:
            raise ValueError(
                f"PDF 文件读取失败：{error}"
            ) from error

    else:
        raise ValueError("目前仅支持 TXT 和 PDF 文件。")
