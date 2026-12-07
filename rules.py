# ClaimMate AI - 理赔材料参考规则
# 当前版本：V0.1
# 注意：以下规则仅用于学习和原型演示，不代表保险公司的正式理赔要求。

CLAIM_MATERIAL_RULES = {

    "医疗费用理赔": [
        {
            "name": "身份证明材料",
            "keywords": ["身份证", "身份证明", "护照"],
            "note": "申请人或被保险人的身份信息"
        },
        {
            "name": "理赔申请材料",
            "keywords": ["理赔申请书", "申请书", "索赔申请"],
            "note": "根据保险公司要求填写的申请材料"
        },
        {
            "name": "诊断证明及病历资料",
            "keywords": ["诊断证明", "门诊病历", "住院病历", "出院记录"],
            "note": "用于说明就诊及诊疗情况"
        },
        {
            "name": "医疗费用票据",
            "keywords": ["医疗发票", "医疗费用票据", "收费票据"],
            "note": "医疗费用相关票据"
        },
        {
            "name": "医疗费用明细",
            "keywords": ["费用清单", "费用明细", "用药清单"],
            "note": "医疗费用具体项目及金额"
        },
        {
            "name": "银行账户信息",
            "keywords": ["银行卡", "银行账户", "账户信息"],
            "note": "申请人收款账户信息"
        }
    ],

    "意外伤害理赔": [
        {
            "name": "身份证明材料",
            "keywords": ["身份证", "身份证明", "护照"],
            "note": "申请人或被保险人的身份信息"
        },
        {
            "name": "理赔申请材料",
            "keywords": ["理赔申请书", "申请书", "索赔申请"],
            "note": "根据保险公司要求填写的申请材料"
        },
        {
            "name": "意外事故证明",
            "keywords": ["事故证明", "交通事故认定书", "公安证明"],
            "note": "根据事故性质及案件情况判断是否需要"
        },
        {
            "name": "诊断证明及病历资料",
            "keywords": ["诊断证明", "门诊病历", "住院病历", "出院记录"],
            "note": "用于说明意外伤害及诊疗情况"
        },
        {
            "name": "医疗费用票据",
            "keywords": ["医疗发票", "医疗费用票据", "收费票据"],
            "note": "如涉及医疗费用申请"
        },
        {
            "name": "医疗费用明细",
            "keywords": ["费用清单", "费用明细", "用药清单"],
            "note": "如涉及医疗费用申请"
        }
    ],

    "身故保险金申请": [
        {
            "name": "保险合同信息",
            "keywords": ["保险合同", "保险单", "保单"],
            "note": "用于核对保险合同信息"
        },
        {
            "name": "受益人身份证明",
            "keywords": ["身份证", "身份证明", "护照"],
            "note": "申请人的身份信息"
        },
        {
            "name": "理赔申请材料",
            "keywords": ["理赔申请书", "申请书", "索赔申请"],
            "note": "根据保险公司要求填写的申请材料"
        },
        {
            "name": "死亡证明材料",
            "keywords": ["死亡证明", "死亡医学证明", "死亡证明书"],
            "note": "用于证明被保险人身故事实"
        },
        {
            "name": "受益人关系证明",
            "keywords": ["亲属关系证明", "户口簿", "结婚证"],
            "note": "根据受益人身份及案件情况判断是否需要"
        },
        {
            "name": "银行账户信息",
            "keywords": ["银行卡", "银行账户", "账户信息"],
            "note": "申请人收款账户信息"
        }
    ]
}


def get_material_rules(claim_type):
    """
    根据理赔场景获取对应的参考材料规则。
    """
    return CLAIM_MATERIAL_RULES.get(claim_type, [])

def check_materials(claim_type, content):
    """
    根据理赔场景和用户提供的文本，
    检查是否出现对应材料的关键词。

    注意：这里只检查文字线索，不代表材料真实、
    有效或符合保险合同要求。
    """

    rules = get_material_rules(claim_type)

    if not isinstance(content, str):
        content = ""

    results = []

    for item in rules:
        matched_keywords = []

        for keyword in item["keywords"]:
            if keyword in content:
                matched_keywords.append(keyword)

        results.append({
            "name": item["name"],
            "matched": len(matched_keywords) > 0,
            "matched_keywords": matched_keywords,
            "note": item["note"]
        })

    return results