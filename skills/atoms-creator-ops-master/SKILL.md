---
name: atoms-creator-ops-master
description: Enforce the fixed Atoms/MGX/Seedance creator-operations workflow for creator first review, fake-traffic checks, audience analysis, second review and pricing, Feishu submission, Gmail triage, script review, collaboration-video review, reinvestment decisions, and creator contracts. Use whenever the user asks to 审核达人、一审、严查假量、提报、二审、砍价、分类或总结达人邮件、审核或修改脚本、复盘合作视频、判断复投，or requests consistent creator-operations rules in a new conversation.
---

# Atoms Creator Ops Master

Read [references/fixed-rules.md](references/fixed-rules.md) completely for every creator-operations task. These rules are mandatory. Read [references/task-routing.md](references/task-routing.md) when choosing a component skill or tool workflow.

The checks below are a quick-entry summary; when wording overlaps, `references/fixed-rules.md` is the single detailed source of truth.

## Core contract

1. Lock the creator identity tuple before analysis: creator/handle, platform, exact homepage URL, report path, quote source, and institution when supplied. Never mix evidence between creators.
2. Review traffic authenticity before recommending or submitting a creator. Missing likes, comments, distributions, or audience evidence means `待补证据`; it never means low fake-traffic risk.
3. Separate `Verified`, `Inferred`, and `Unknown`. Content fit, views, and engagement do not prove paid conversion.
4. Apply the campaign's geography, age, beginner-friendliness, content-fit, and dedicated-video gates before pricing.
5. Give the highest initial sourcing-sheet status as `待定备选`. Never write `合作` or `需砍价` during initial review.
6. Do not create a Feishu price-review record unless the current user message explicitly says `提报`, `填写`, or `填入新达人价格审核表`.
7. Keep Gmail read-only unless the user explicitly authorizes sending, drafting, label changes, or read-state changes.
8. Use the user's newest task instruction over older preferences when they conflict.
9. Before every Atoms creator email summary, refresh and cross-check both user-designated Feishu table entry points in the Gmail section of `references/fixed-rules.md`; report unavailable or incomplete checks honestly.

## Mandatory fake-traffic gate

For every creator review, inspect or explicitly request:

- Latest 10-20 comparable posts/videos, prioritizing the last 30-90 days.
- Median views and trimmed average; do not price from one viral post or follower count.
- View, like, comment, and share relationships where available.
- Distribution shape: natural variance, outliers, mechanically stable plateaus, sudden spikes, and follower/reach inversion.
- Comment quality: specific discussion versus repeated praise, unrelated text, keyword prompts, auto-DM/resource comments, or comment counts that conflict with likes.
- Sponsored-versus-organic performance and any Modash/HypeAuditor authenticity figures.

Report one of:

- `假量：风险大` only with strong abnormal evidence.
- `假量：风险中` for mixed signals or material anomalies; missing proof alone is `无法判断，待补证据`.
- `假量：风险小` only after multiple recent posts have coherent interaction and no material anomaly.
- `无法判断，待补证据` when the platform/report does not expose enough evidence.

Never call an account “all fake followers” without direct evidence. Describe the anomaly and the missing verification instead.

## Route component skills

## 审核阶段入口

- 一审/初筛：`kol-auto-review`；如果有 Modash、HypeAuditor 或受众截图，再加 `creator-audience-analysis`。
- 二审/报价/砍价：`kol-second-review`，必须重新检查内容、假量、受众、近期有效播放量和报价经济性。
- 一审后明确提报：先完成一审或二审实质审核，再用 `creator-review-submit` 实际写入并回读飞书。

## 其他专项路由

- Audit plus explicit Feishu submission: `creator-review-submit` after the substantive audit.
- Pre-filming script audit or rewrite: `creator-script-review`.
- Published collaboration video analysis: `creator-collab-video-analysis`.
- Full collaboration report: `creator-full-collaboration-report`.
- Reinvestment decision: `creator-video-reinvestment-review`.
- Contract generation: `influencer-contract-fill` plus the Documents skill.

Use built-in Browser, PDF, Documents, and spreadsheet capabilities as needed; they are runtime dependencies and are not duplicated in this skill.

## Output discipline

- Lead with the decision and the main risk.
- For quick creator review, keep the final paragraph operational: who the creator is, why the content fits or does not fit, traffic risk, audience/geography risk, and whether to keep as `待定备选` or reject.
- When evidence conflicts, prefer current verified reports over sourcing-sheet inference.
- Do not repeat old creator records or use previous creator data unless the current task names that creator and the evidence is revalidated.
