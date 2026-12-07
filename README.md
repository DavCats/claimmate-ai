
# ClaimMate AI

**AI-powered Insurance Claim Document Pre-check Assistant**

## 在线体验

**Live Demo:** https://claimmate-ai-dve6czvwp8nrtttn3krvwk.streamlit.app/

**GitHub Repository:** https://github.com/DavCats/claimmate-ai

ClaimMate AI 是一个面向保险理赔材料准备场景的规则驱动型预审原型。它通过文件文字提取和关键词规则匹配，辅助用户了解理赔申请材料的准备情况。

## 1. 项目背景

保险理赔申请通常涉及多种材料，例如身份证明、诊断证明、医疗费用票据和费用明细等。

申请人可能不清楚需要准备哪些材料，也难以快速了解已准备的材料是否覆盖参考清单。

ClaimMate AI 尝试通过数字化方式改善材料整理和初步检查体验。

## 2. 产品目标

构建一个可运行的理赔材料预审助手，实现：

- 根据理赔场景展示参考材料清单
- 读取 TXT 和可提取文字的 PDF 文件
- 提取文件中的文字内容
- 根据关键词规则识别材料线索
- 生成逐项检查结果和预审概览

## 3. 当前支持的功能

| 功能 | 状态 |
|---|---|
| 医疗费用理赔场景 | 已实现 |
| 意外伤害理赔场景 | 已实现 |
| 身故保险金申请场景 | 已实现 |
| TXT 文件读取 | 已实现 |
| 普通 PDF 文字提取 | 已实现 |
| PDF 字符标准化（NFKC） | 已实现 |
| 材料关键词匹配 | 已实现 |
| 预审结果展示 | 已实现 |
| 扫描件 OCR | 尚未实现 |
| LLM 智能理解 | 尚未实现 |
| RAG 知识检索 | 尚未实现 |
| Agent 工作流 | 尚未实现 |

## 4. 技术架构

- Python 3.12
- Streamlit 1.68.0
- pypdf 7.3.0
- pytest 9.2.0
- Rule-based Validation

项目采用模块化设计：

```text
claimmate-ai/
├── app.py
├── rules.py
├── document_reader.py
├── document_reader_manual_check.py
├── requirements.txt
├── README.md
├── .gitignore
├── sample_medical_claim.txt
├── sample_medical_claim.html
├── sample_medical_claim.pdf
└── tests/
    ├── test_rules.py
    └── test_document_reader.py
```

模块职责：

- app.py：网页界面与业务流程控制
- rules.py：理赔材料参考规则和关键词检查
- document_reader.py：TXT、PDF 文件读取和文字提取
- tests/：自动化测试代码
- document_reader_manual_check.py：手动文件读取测试脚本

## 5. 本地运行

### 创建虚拟环境

```bash
python -m venv .venv
```

### 激活虚拟环境（Windows）

```bash
.venv\Scripts\activate
```

### 安装依赖

```bash
python -m pip install -r requirements.txt
```

### 启动应用

```bash
python -m streamlit run app.py
```

浏览器访问：

http://localhost:8501

### 运行自动化测试

```bash
python -m pytest -v
```

当前版本包含 12 项自动化测试，覆盖规则匹配、TXT 文件读取、PDF 文字提取和异常处理。

## 6. 当前版本限制

当前版本属于学习和个人作品集演示原型。

- 仅支持 TXT 和可提取文字的 PDF
- 不支持扫描件 OCR
- 通过关键词匹配识别文字线索
- 不能判断材料真实性或有效性
- 不能判断保险责任或作出拒赔结论
- 不能替代保险公司的正式理赔审核

未识别到文字线索不代表材料实际缺失。

实际理赔材料要求应以保险合同及保险公司正式通知为准。

## 7. 后续迭代计划

### V0.2：OCR 能力

- 支持图片和扫描 PDF
- 增加 OCR 识别结果及置信度展示
- 支持人工校正

### V0.3：智能材料分类

- 引入大模型辅助理解材料内容
- 改进材料分类和信息抽取

### V0.4：RAG 知识检索

- 接入经过授权的保险条款和材料规则
- 提供规则来源和引用

### V0.5：Agent 工作流

- 任务拆解
- 工具调用
- 状态管理
- 异常处理
- 人工复核机制

## 8. 数据安全

本项目仅使用虚构测试材料进行开发和演示。

请勿上传真实客户身份证、保单、病历、银行卡或其他个人敏感信息。

不要将未经授权的保险公司内部资料提交到公开仓库。

## 9. 项目定位

ClaimMate AI 是一个用于展示 AI 产品设计、Python 应用开发、文档解析、规则引擎及自动化测试实践的个人作品集项目。

本项目不是保险公司的正式理赔系统。
