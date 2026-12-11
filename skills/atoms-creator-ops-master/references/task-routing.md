# Task routing

| User request | Primary skill | Required companion or rule |
|---|---|---|
| 一审/初审、审核达人、是否合作、快速审核、严查假量 | `kol-auto-review` | Always apply `fixed-rules.md`; add `creator-audience-analysis` for reports/screenshots |
| 二审、报价、砍价、最高价 | `kol-second-review` | Recheck content and fake traffic independently before price |
| 提报、填入新达人价格审核表 | `creator-review-submit` | Complete audit first; then create and `record-get` |
| 人群、年龄、地区、受众购买力 | `creator-audience-analysis` | Keep Verified/Inferred/Unknown separate |
| 审核或修改脚本 | `creator-script-review` | Demand awakening, real business demo, proof, CTA |
| 分析已发布合作视频 | `creator-collab-video-analysis` | Public metrics plus approved internal dashboard only |
| 完整达人合作报告 | `creator-full-collaboration-report` | Combine channel, audience, video, conversion, and final decision |
| 是否复投、低转化能否优化 | `creator-video-reinvestment-review` | Separate optimization potential from investment decision |
| 生成达人合同 | `influencer-contract-fill` | Use exact email terms and render/visually verify DOCX |
| 审核标签邮件并分类 | `atoms-creator-ops-master` | Read-only Gmail, four buckets, deduplicate, preserve unread |

When several tasks appear together, route in this order:

1. Identity and evidence lock.
2. Fake-traffic gate.
3. Content/audience fit.
4. Price or script/video analysis.
5. Write action only when explicitly authorized.
6. Read back and verify every external write.
