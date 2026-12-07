from rules import get_material_rules, check_materials


def test_get_material_rules_returns_medical_materials():
    rules = get_material_rules("医疗费用理赔")

    assert len(rules) == 6
    assert rules[0]["name"] == "身份证明材料"


def test_unknown_claim_type_returns_empty_list():
    rules = get_material_rules("未知理赔场景")

    assert rules == []


def test_check_materials_detects_matching_keywords():
    results = check_materials(
        "医疗费用理赔",
        "申请人身份证、医疗发票、住院病历"
    )

    result_by_name = {item["name"]: item for item in results}

    assert result_by_name["身份证明材料"]["matched"] is True
    assert result_by_name["医疗费用票据"]["matched"] is True
    assert result_by_name["诊断证明及病历资料"]["matched"] is True


def test_check_materials_marks_unmatched_materials_false():
    results = check_materials(
        "医疗费用理赔",
        "这是一段没有理赔材料关键词的普通文本"
    )

    assert all(item["matched"] is False for item in results)


def test_check_materials_handles_non_string_content():
    results = check_materials("医疗费用理赔", None)

    assert all(item["matched"] is False for item in results)