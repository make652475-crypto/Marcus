---
name: kol-auto-review
description: Perform first-round creator/KOL review (一审/初审) from channel or profile links before outreach or sponsorship decisions by identifying the creator's positioning, content DNA, recent performance, and public audience clues, then comparing that evidence with the campaign target-user profile and deciding whether to pursue the creator. Use when the user asks to analyze, audit, screen, vet, pre-review, qualify, approve, reject, score, shortlist, or decide whether a creator/influencer/KOL is worth contacting or adding to a campaign pipeline. Also use for Atoms/MGX/Vibe Business, AI website builder, one-person business, AI app builder, creator expansion pool, and sponsor-fit decisions. Do not use this skill for second-round price approval when the user explicitly says 二审; use kol-second-review instead.
---

# KOL Auto Review

## Overview

Evaluate a creator before collaboration. Combine channel analysis and cooperation-fit review in one pass. First answer “what kind of creator is this?”, then answer “does this creator match our target user and campaign goal well enough to pursue?”. Produce a decision card that answers whether the team should proceed, what deal structure fits, what price stance is defensible, what risks need checking, and what proof is missing.

This is the default pre-collaboration gatekeeper for natural-language requests such as “审核达人”. For explicit second-round approval and price negotiation, use `kol-second-review`. For post-campaign performance analysis, use `creator-full-collaboration-report` or `creator-video-reinvestment-review` as appropriate.

## Inputs

Use any provided inputs:

- Creator profile/channel URLs across YouTube, TikTok, Instagram, X/Twitter, XiaoHongShu, Bilibili, Reddit, LinkedIn, personal site, newsletter, or community.
- Product, campaign, ICP, market, language, target geography, budget range, CPA/payback target, and desired placement type.
- Example videos/posts, previous sponsorships, pitch notes, rate card, media kit, screenshots, comments, or audience reports.
- User-provided brand constraints, red lines, competitor list, or collaboration preferences.

If key inputs are missing, still produce the review with `Unknown` fields. Ask the user only when a decision would be misleading without the missing constraint, such as product category or maximum budget.

## Data Collection

Use public data first. If the user provided platform URLs or asks to research a creator, load and use `agent-reach` as the collection layer when available.

Suggested collection order:

1. Run `agent-reach doctor --json` when Agent Reach is available and platform access matters.
2. Gather profile basics: handle, platform, follower/subscriber count, channel age when visible, country/language signals, website links, product links, communities, and business model.
3. Sample recent content:
   - Default: last 10-20 posts/videos where feasible.
   - Include titles, dates, views, likes, comments, duration, topic, format, and sponsorship signs.
   - Prefer the last 90 days for current momentum; mark older data as stale.
4. Gather transcript/caption text for the most relevant long-form videos when available.
5. Review comments and external discussion only as supporting evidence, not as verified conversion data.
6. Use provided Modash/HypeAuditor/audience reports as stronger evidence than public inference for demographics.

Useful Agent Reach commands:

- YouTube metadata: `yt-dlp --dump-json "VIDEO_URL"`
- YouTube subtitles: `yt-dlp --write-sub --write-auto-sub --sub-lang "zh-Hans,zh,en,ko,tr,es,pt,ar" --skip-download -o "/tmp/%(id)s" "VIDEO_URL"`
- YouTube search: `yt-dlp --dump-json "ytsearch10:CREATOR_OR_TOPIC"`
- Bilibili search: `bili search "QUERY" --type video -n 10`
- X/Twitter: use the backend shown by `agent-reach doctor`, such as `twitter search "QUERY" -n 20`
- XiaoHongShu/Reddit/LinkedIn: use the Agent Reach backend shown as active by doctor.
- Any blocked page fallback: `curl -s "https://r.jina.ai/URL"`

Do not invent private metrics, rates, conversions, revenue, or audience demographics. Label inferred signals clearly.

## Review Workflow

1. Define the buying context:
   - Product/category, target customer, target country/language, budget, required platform, and campaign goal.
   - If no product is provided, infer only generic creator quality and say product fit is provisional.
2. Build the creator snapshot and classify the creator:
   - Platform reach, active channels, content niche, language, update cadence, recent performance trend, and public business signals.
   - Analyze the latest visible sample (default 10–20 items where feasible), assign primary content types, and summarize Content DNA.
   - Identify the creator's main positioning: AI, coding, SaaS, startup, business, productivity, automation, no-code, marketing, e-commerce, creator economy, consultant, agency, freelancer, developer, or other.
3. Evaluate audience fit:
   - Geography/language fit, audience intent, buyer persona, professional maturity, founder/developer/marketer/student fit, and likely purchasing power.
4. Evaluate content and conversion potential:
   - Hook strength, teaching/explaining ability, credibility, proof moments, product-demo ability, CTA discipline, and ability to integrate sponsorship naturally.
   - For Atoms/MGX or AI business launch campaigns, read [references/atoms-review-rubric.md](references/atoms-review-rubric.md) and score demand-awakening ability before generic content fit.
5. Evaluate commercial and operational risk:
   - Fake/low-quality engagement signs, audience mismatch, brand safety, over-sponsored feed, inconsistent cadence, weak comments, controversial content, hidden paid promotions, late delivery risk, or lack of clear contact path.
6. Estimate partnership fit:
   - Recommend a deal type: flat sponsorship, affiliate-only, hybrid, free product, bundle, long-term ambassador, or reject.
   - Give a price stance: good value, acceptable if under X, negotiate down, test-only, or not enough evidence.
   - If exact pricing evidence is missing, give a defensible range only when public views and sponsor quality support it; otherwise provide a negotiation checklist.
7. Make the cooperation decision only after the creator classification and target-user comparison are complete.
8. Output a decision card using the format below.

## Decision Rules

Use the detailed rubric in [references/review-rubric.md](references/review-rubric.md) when the task needs scoring, ranking, shortlisting, or price advice.

For Atoms/MGX, AI website builder, Vibe Business, AI business launch, or one-person business campaigns, also use [references/atoms-review-rubric.md](references/atoms-review-rubric.md). Do not treat Atoms as a generic website builder; judge whether the creator can make viewers feel they need a revenue-ready business system.

Default decision labels:

- `Strong Yes`: high audience fit, strong content proof, healthy recent performance, and manageable risk.
- `Test First`: promising but missing proof, uncertain audience, or price must be capped.
- `Negotiate / Conditional`: good creator but current offer is overpriced, risky, or requires a specific placement constraint.
- `Pass`: weak fit, weak content, low-quality engagement, brand risk, or poor economics.
- `Need More Data`: decision depends on missing audience report, price, product context, or recent content access.

Prefer a conservative decision when data is thin. A creator can be exciting and still be `Test First`.

### Atoms/MGX output override

For Atoms/MGX/Seedance creator operations, use the Chinese operational states
`待定备选`, `不合作`, or `待补证据` in the conclusion and any sourcing-sheet
writeback. The generic labels above may be used as explanatory descriptors, but
`Strong Yes` or `Test First` must not be presented as approval, and `Negotiate /
Conditional` is reserved for the separate second-review workflow.

### Atoms initial-review writeback rules

When the user asks to write an initial review result back to a sourcing sheet, the highest allowed operational status is `待定备选`. Never write `合作`, `确认可合作`, or any equivalent approval state during initial review, even when the creator is an excellent fit. Narrative recommendations such as `Strong Yes` describe content fit only; the sheet status remains `待定备选` until a later review and negotiation decision.

Write `不合作` instead of `待定备选` when any of these direct-rejection gates is met:

- The leading audience country is India or South Africa, or another market the user has explicitly excluded for the campaign. Stop the substantive audit unless the user explicitly grants an exception.
- Recent views and visible interaction are materially inconsistent, or comments are substantially templated, repeated, unrelated, or dominated by keyword/auto-DM prompts. Strong patterns such as comments repeatedly exceeding likes, very low engagement together with 20%+ fake followers, or mechanically stable views should not be preserved as a candidate merely because the topic fits. Describe this as traffic-quality risk, not proven fraud.
- The creator relies mainly on `free`, `free unlimited`, giveaways, roadmaps, or comment-to-receive-resource hooks and there is no verified paid-conversion evidence. This audience is likely to optimize for free access rather than paid SaaS.
- The content is primarily deep engineering, professional coding, or expert implementation and is not explained in a lifestyle-oriented, beginner-friendly way for AI beginners.
- The account is too broad or its strongest content lacks a concrete Atoms/MGX use case. Adjacent AI or tech language alone is insufficient.
- The combined 13-24 audience is at least 50% unless the campaign explicitly targets younger users. A 35-49% share is a material risk and cannot support a high fixed fee by itself.
- A low-ROI geography is combined with suspicious traffic or weak buyer intent.
- The creator is already under internal cooperation, is an unresolved duplicate, or has a prior active record. Do not create another candidate record unless the user explicitly requests a fresh resubmission for a new institution, quote, or materially new evidence; preserve the old record rather than overwriting its history.

If verified Modash/HypeAuditor data conflicts with a sourcing-sheet inference, use the current verified report for the decision and call out the conflict. Do not keep a creator at `待定备选` when the verified report triggers a direct-rejection gate.

## Output Format

Write in Chinese unless the user asks otherwise.

Default to a concise Markdown review card:

```markdown
# KOL 自动审核卡：CREATOR

## 结论
- 决策：Atoms/MGX：待定备选 / 不合作 / 待补证据；通用 KOL：Strong Yes / Test First / Negotiate / Pass / Need More Data
- 推荐合作方式：
- 建议预算/价格立场：
- 关键理由：
- 最大风险：

## 达人快照
- 平台与主页：
- 内容定位：
- 近期表现：
- 受众判断：
- 商业信号：

## 评分
| 维度 | 分数 | 证据 |
|---|---:|---|
| Audience Fit | /5 | |
| Demand Awakening | /5 | |
| Content Quality | /5 | |
| Conversion Potential | /5 | |
| Brand Safety | /5 | |
| Deal Economics | /5 | |
| Operational Confidence | /5 | |

## 审核要点
- 值得合作的原因：
- 谨慎/拒绝原因：
- 适合的投放脚本方向：
- 谈判建议：
- 还需要补充的数据：
```

For multiple creators, produce a comparison table first, then one compact card per finalist.

## Style

- Be decision-oriented and evidence-based.
- Separate verified facts from inference.
- Use `Unknown` for missing fields.
- Keep the two judgments visibly separate: (a) creator type/content positioning and (b) cooperation recommendation against the stated target-user profile.
- Treat target-user fit as an evidence-based assessment, not proof of paid conversion. Mark public inference, analytics-backed facts, and missing backend evidence separately.
- Cite concrete public signals: titles, dates, view ranges, content examples, transcript moments, comment patterns, or linked business products.
- Do not over-score creators solely because they have large followers.
- Do not recommend a high flat fee without recent view consistency or strong conversion logic.
