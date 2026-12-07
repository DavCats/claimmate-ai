
import streamlit as st

from rules import get_material_rules, check_materials
from document_reader import extract_text_from_file


# 网页基本配置
st.set_page_config(
    page_title="ClaimMate AI",
    page_icon="📄",
    layout="wide"
)

# 产品标题
st.title("📄 ClaimMate AI")
st.subheader("智能保险理赔材料完整性预审助手")

st.write(
    "通过文件文字提取与规则检查，辅助用户了解理赔申请材料的准备情况。"
)

st.divider()

# 产品安全提示
st.warning(
    "本项目为学习和作品集演示原型。"
    "不判断保险责任、不作拒赔结论，也不代替保险公司的正式审核。"
)

# 第一步：选择理赔场景
st.header("第一步：选择理赔场景")

claim_type = st.selectbox(
    "请选择理赔类型",
    [
        "医疗费用理赔",
        "意外伤害理赔",
        "身故保险金申请"
    ]
)

# 第二步：显示参考材料清单
st.header("第二步：理赔材料参考清单")

material_rules = get_material_rules(claim_type)

st.write(f"当前场景：**{claim_type}**")

for index, item in enumerate(material_rules, start=1):
    st.markdown(f"**{index}. {item['name']}**")
    st.caption(item["note"])

st.divider()

# 第三步：上传理赔材料
st.header("第三步：上传理赔材料")

uploaded_files = st.file_uploader(
    "请选择 TXT 或 PDF 文件",
    type=["txt", "pdf"],
    accept_multiple_files=True
)

# 提取上传文件中的文字
extracted_documents = []

if uploaded_files:

    st.subheader("文件读取结果")

    for uploaded_file in uploaded_files:

        try:
            extracted_text = extract_text_from_file(uploaded_file)

            extracted_documents.append(
                (uploaded_file.name, extracted_text)
            )

            st.success(
                f"文件读取成功：{uploaded_file.name}"
            )

            st.caption(
                f"提取文字长度：{len(extracted_text)} 个字符"
            )

            with st.expander(
                f"查看提取内容：{uploaded_file.name}"
            ):
                st.text(extracted_text)

        except Exception as error:

            st.error(
                f"文件读取失败：{uploaded_file.name}"
            )

            st.caption(str(error))


# 合并所有文件提取的文字
combined_uploaded_text = "\n\n".join(
    f"文件名称：{name}\n{text}"
    for name, text in extracted_documents
)

st.divider()

# 第四步：允许用户补充文字
st.header("第四步：补充材料文字")

supplementary_text = st.text_area(
    "如有需要，可以补充其他材料描述",
    placeholder="例如：另外还提交了银行账户信息……",
    height=120
)

# 第五步：执行材料预审
st.header("第五步：材料预审")

if st.button("开始材料预审", type="primary"):

    all_text_parts = []

    if combined_uploaded_text.strip():
        all_text_parts.append(combined_uploaded_text)

    if supplementary_text.strip():
        all_text_parts.append(supplementary_text)

    final_text = "\n\n".join(all_text_parts)

    if not final_text.strip():

        st.warning(
            "请先上传 TXT/PDF 文件，或输入补充材料文字。"
        )

    else:

        results = check_materials(
            claim_type,
            final_text
        )

        matched_count = sum(
            1 for item in results if item["matched"]
        )

        unrecognized_count = (
            len(results) - matched_count
        )

        st.subheader("预审结果概览")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "参考材料项目",
            len(results)
        )

        col2.metric(
            "识别到文字线索",
            matched_count
        )

        col3.metric(
            "暂未识别到线索",
            unrecognized_count
        )

        st.divider()

        st.subheader("逐项检查结果")

        for item in results:

            if item["matched"]:

                st.success(
                    f"已识别到材料线索：{item['name']}"
                )

                st.write(
                    "匹配关键词：" +
                    "、".join(item["matched_keywords"])
                )

            else:

                st.warning(
                    f"暂未识别到文字线索：{item['name']}"
                )

            st.caption(item["note"])

        st.info(
            "注意：未识别到文字线索，不代表材料实际缺失。"
            "本系统目前只进行文本关键词匹配，"
            "不能判断材料真实性、有效性或是否符合保险合同要求。"
            "最终材料要求以保险公司正式通知为准。"
        )

# 当前申请信息
st.divider()

st.subheader("当前申请信息")

st.write(f"理赔场景：{claim_type}")

st.write(
    f"参考材料项目数：{len(material_rules)}"
)

st.write(
    f"成功读取文件数：{len(extracted_documents)}"
)
