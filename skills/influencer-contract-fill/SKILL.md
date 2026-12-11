---
name: influencer-contract-fill
description: "用已确认商务信息填充达人的 Word 合同，只替换模板中的指定修订字段，保留正文、样式、签名和表格。适用于已有批准模板和明确合作条件的场景。"
---

# 达人合同填充

1. 获取用户有权使用的 DOCX 模板与已确认的邮件、报价或订单。核对合同日期、金额及币种、发布平台、交付时间、推广短链、付款条件以及交付形式。款项或权益有冲突时先指出冲突。
2. 用 Word 的修订模式把待填字段写为 `{{agreement_date}}` 这类标记，且每个标记独占一个修订插入组。永久条款、表格、签字区域及不需改动的修订保留原样。金额和百分比只填数值时，模板应保留相应的货币和百分号。相同字段可重复出现。
3. 可用 `python scripts/fill_contract_slots.py --print-schema` 查看字段，准备只包含模板实际用到字段的 JSON。执行 `python scripts/fill_contract_slots.py --template approved-template.docx --values values.json --output creator-contract.docx`。脚本需要 Python 3，使用标准库。
4. 脚本通过后使用 Word 或 Documents 技能打开最终文件，逐页检查修订文本、表格、签名和分页。记录填充的字段，交付最终 DOCX。模板使用其他定位机制时，先另存模板副本并为需要填写的修订插入适配标记。
