
from pathlib import Path
from document_reader import extract_text_from_file


# 模拟 Streamlit 上传的文件对象
class LocalTestFile:

    def __init__(self, file_path):
        path = Path(file_path)
        self.name = path.name
        self.content = path.read_bytes()

    def getvalue(self):
        return self.content


# 创建测试文件对象
test_file = LocalTestFile("sample_medical_claim.pdf")

# 调用文件读取模块
extracted_text = extract_text_from_file(test_file)

# 输出测试结果
print("=" * 40)
print("ClaimMate AI 文件读取测试")
print("=" * 40)

print("文件名称：", test_file.name)
print("读取状态：成功")
print("-" * 40)
print("提取的文件内容：")
print(extracted_text)
print("=" * 40)
