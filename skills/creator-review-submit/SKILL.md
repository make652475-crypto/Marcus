---
name: creator-review-submit
description: Audit a creator/KOL and, when the user says 提报 or asks to fill the 新达人价格审核表, actually create and verify the Feishu Base record. Use for Atoms/MGX/Seedance creator screening, pricing review, fake-traffic checks, audience assessment, or creator submission.
---

# Creator Review and Feishu Submission

Use `kol-auto-review` or `kol-second-review` for the substantive audit when applicable. Use the authorized `lark-cli --as user` route for every Feishu Base read or write.

## Decision

- If the user asks only to audit, return the review; do not create a record.
- If the user says `提报`, `填写`, `填入新达人价格审核表`, or explicitly asks to add the creator to the 新达人价格审核表, create the record instead of merely drafting text. A generic `填入` request alone is not authorization for a new record.
- Do not submit a creator that is clearly not eligible unless the user explicitly asks to log that rejection.

## Required Review Boundaries

- Verify recent views, audience geography, engagement/fake-traffic signals, topical fit, and any quoted price from reliable user-provided or first-party data.
- Do not invent quote, audience, or conversion data. Leave an unknown initial quote blank.
- If current Modash/HypeAuditor data conflicts with a sourcing-sheet geography, age, gender, authenticity, or performance value, use the current verified report and state the conflict. A campaign hard exclusion discovered in the report blocks submission unless the user explicitly overrides it.
- Use one normalized vertical only: `General AI`, `AI Tools`, `Vibe Coding`, `AI Video`, `AI Coding`, `AI Tech`, `AI Business`, `AI Make Money`, `Entrepreneurship`, `Coding Tutorial`, `Developer Lifestyle`, `AI News`, `AI Agent`, `AI Workflow`, `No Code`, `Web Developer`, `Tech`, `Designer`, `E-commerce`, `AI & Finance`, `3D Printing`, `Startup`, `Internet`, or `SEO`.

## Feishu Submission

Target table:

Use the Feishu Base URL and submission view specified for this campaign. Confirm the table and fields before writing.

1. Resolve the URL, read fields, and search the homepage/handle for an existing record.
2. Write a new record using `lark-cli base +record-batch-create --as user`. Use the institution only when the user specifies it; do not infer it.
3. Fill: `达人名字` (the handle after `@`), `渠道`, raw `达人主页` URL, single `达人垂类`, `近十条均播` when verified, USD `初次报价` when verified, `提报人`, and the required remarks.
4. Initial review can only be written as `待定备选`; in this target Base, use the existing initial-review tier `P2` as that operational equivalent. Never write `合作`, `确认可合作`, `合作完成`, or populate execution-stage cooperation fields during initial review. Do not write CPM.
5. Read the created record back with `+record-get`. State that it was actually written and report the read-back result.

Before creating, apply the direct-rejection gates in `kol-auto-review`, including primary audience country excluded by the campaign, fake or templated interaction patterns, free-only audience hooks, professional engineering content that is not beginner-facing, overly broad content, very young audiences, low-ROI geography combined with suspicious traffic, and unresolved internal/duplicate creators. These cases should be written as `不合作` in a sourcing sheet and should not be submitted to the new-creator price table unless the user explicitly asks to log the rejection.

If the traffic evidence is incomplete, preserve `无法判断，待补证据`; never convert the uncertainty to `风险小` just to complete the record. Pause the submission or state the unresolved risk before any authorized write.

## Fixed `提报人备注` Format

Write exactly four lines and nothing else:

```text
地区：<one country>
假量：风险大/风险中/风险小
垂类：<one normalized vertical>
人群：2分/3分
```

Use `2分` only when the audience is verified as female-heavy or the combined 13-24 audience is verified as high. Use `3分` only when the evidence supports neither condition. If age/gender evidence is missing, do not infer either score; pause the submission or state the unresolved evidence.

## `预计砍价方案@提报人`

Write a concise decision only: fit, first-round/target/maximum price when the evidence supports it, collaboration format, and material conditions such as competitor exclusivity, first-line link, pinned comment, paid usage, multi-platform distribution, or payment terms. Do not put factual audience details, long audits, or CPM here.
