---
name: kol-second-review
description: Review creators/KOLs in a second-round sponsorship approval workflow and give defensible price recommendations. Use when the user asks for 达人二审, KOL 二审, creator second review, sponsorship pricing, CPM-based offer caps, whether to cooperate with a creator, how much to quote, how much to counteroffer, or whether to pass/renegotiate based on creator quality, audience geography, recent views, and Atoms/MGX campaign fit.
---

# KOL Second Review

This is the second-round commercial review entry point. Do not use it as a
substitute for the first review: when creator positioning, basic content fit, or
mandatory traffic evidence has not been established, route through `kol-auto-review`
first and carry the verified evidence into this review.

## Overview

Use this skill to make second-round creator sponsorship decisions with price as the central output. Anchor every recommendation in effective views, audience geography CPM, creator quality, and negotiation leverage.

Default to a hard-negotiation buyer stance. Do not be polite with the budget: start from a conservative low anchor, cut inflated quotes aggressively, and pass quickly when the economics do not work.

Write in Chinese unless the user asks otherwise. Be direct: the user needs a decision and a price, not a generic creator profile.

## Required Inputs

Use whatever the user provides. Mark missing fields as `Unknown`; do not invent private metrics.

- Creator name and platform/profile link
- Proposed placement: YouTube dedicated, YouTube integration, TikTok, IG Reel, Shorts, Newsletter, community, package, or affiliate
- Creator quote/rate card if available
- Recent view data, preferably last 10-20 posts/videos and recent sponsored videos
- Main audience countries/regions, language, age, and creator-audience fit if available
- Public signals: content examples, comment quality, sponsor history, Modash/HypeAuditor screenshots, channel notes, previous Atoms results

If price advice would be misleading without a quote, expected views, or main geography, still provide a provisional low/medium/high stance and list the missing data needed to finalize.

Treat user-provided fake-engagement or comment-quality labels as unverified notes, not facts. The reviewer must independently inspect recent videos, engagement ratios, comment counts, comment content when available, and sponsored-vs-organic performance before writing `评论` or `假量` conclusions.

## Core Workflow

1. Define the buying context: product/campaign, target users, target markets, placement type, and whether this is first test or reinvestment.
2. Review account content before pricing. Judge whether the creator can naturally sell Atoms/MGX through AI website building, AI coding, AI agents, one-person business, SaaS monetization, ecommerce operations, founder/productivity use cases, or Seedance-style AI video generation workflows. AI video creators are relevant when their content covers video generation, product ads, UGC ads, short-form production, faceless channels, creative automation, or marketing asset creation. Do not recommend a creator only because views, geography, or CPM look good.
3. Build the creator snapshot: content niche, platform, recent performance, audience signals, comment quality, sponsorship behavior, and operational risks.
4. Independently check engagement quality. Review recent view/like/comment distribution, abnormal spikes, repeated low-comment high-view posts, member-only/deleted gaps, and visible comment content if accessible. State when only metadata was available.
5. Estimate effective views. Prefer recent median views for similar content, then trimmed average of recent posts. Do not use one-off viral views as the base.
6. Select CPM by geography and format. Read `references/cpm-pricing.md` when country/region pricing matters or when the user provided an audience geography file.
7. Calculate the base price:
   - Long video: `effective_views / 1000 * target_long_video_CPM`
   - Short video: `effective_views / 1000 * target_short_video_CPM`
   - Package: price the main platform first; treat secondary platforms as discounted add-ons or negotiation benefits unless they have standalone conversion proof.
   - Recommended opening offer: usually 40%-70% of the calculated cap, lower when quote is inflated or data is weak.
   - Max acceptable price: a real walk-away ceiling, not a friendly compromise.
8. Adjust for creator quality and risk:
   - Raise toward the CPM ceiling for vertical content, real comments, stable views, strong demo ability, high-value markets, and past conversion.
   - Cut aggressively for no face, fake comments, weak relevance, low-value geography, unstable views, poor sponsor performance, or inflated quote.
9. Recommend deal structure: flat fee, capped flat fee, package, multi-month test, affiliate-only, free product/credits, in-house outreach, or pass.
10. Output a decision card with a clear recommended price and max acceptable price.

## Price Stance Rules

Use conservative pricing when data is thin.

- `Strong Yes`: strong fit, real engagement, stable recent performance, good audience geography, and price at or below calculated cap.
- `Test First`: promising but missing proof, new creator, uncertain conversion, or only works at a capped low price.
- `Negotiate / Conditional`: creator is useful but quote exceeds defensible price, or cooperation needs added rights/placement constraints.
- `Pass`: weak fit, fake/low-quality engagement, poor geography economics, bad brand safety, or quote far above likely value.
- `Need More Data`: cannot price responsibly because expected views, geography, quote, or placement is missing.

When choosing between `Negotiate` and `Pass`, favor `Pass` if the required discount is unrealistic, the creator has weak leverage, or the team would spend too much time negotiating a marginal deal.

## Quality Multipliers

Use these as judgment heuristics, not rigid formulas:

- `1.0-1.25x`: exceptional creator with highly vertical AI builder / AI coding / AI agent / SaaS monetization / AI video generation audience, credible presenter, stable views, high-value geography, strong demo ability, real buyer comments, or proven historical conversion. Use this premium rarely.
- `0.7-1.0x`: relevant but not exceptional creator, adequate comments, acceptable recent view consistency, no major risk.
- `0.3-0.6x`: broad AI tools, weak integration fit, no face, recent decline, limited comments, inflated quote, or uncertain audience buying power.
- `0-0.3x`: fake engagement, audience mismatch, low-value geography, poor historical ROI, or content cannot naturally sell the product.

Default to the lower half of the multiplier range. Move upward only when there is concrete evidence, not because the creator looks famous or asks confidently.

## Hard-Cut Negotiation Rules

- If quoted price is more than 2x the calculated cap: counter at 40%-50% of quote or lower; pass if the creator cannot move close to the cap.
- If quoted price is more than 3x the calculated cap: usually pass; only make a low anchor if the creator is strategically important.
- If effective views are uncertain: price on the low view band and ask for added deliverables instead of increasing cash.
- If comments look fake or engagement quality is weak: do not negotiate upward; either lowball for a test or pass.
- If no face/no trust but content is relevant: cap at 40%-70% of normal price.
- If region CPM is low or marked do-not-cooperate: do not let creator quality override economics unless there is proven historical conversion.
- If the creator has no strong alternative value, do not "meet in the middle"; hold the anchor or walk away.

## Negotiation Levers

When quote is high but the creator is worth pursuing, ask for one or more:

- Lower first-test fee with higher follow-up budget if performance is good
- YouTube dedicated plus pinned comment, description link, title/thumbnail/logo requirement
- TikTok/IG/Shorts reposts, with 90-day Spark Ads or投流码 when relevant
- Newsletter/community inclusion
- Multi-video package released monthly, not all at once
- Affiliate or hybrid fee with commission
- Make-good,补发, discount on next collaboration, or milestone-based payment for reinvestment
- Better script control: founder/use-case story, competitor comparison, template/demo case, or vertical business case

## Output Format

For one creator, use this concise card:

```markdown
## 二审结论：CREATOR

- 决策：Strong Yes / Test First / Negotiate / Pass / Need More Data
- 推荐价格：
- 最高接受价：
- 建议合作方式：
- 价格计算：
  - 预计有效播放量：
  - 主要受众地区：
  - 适用 CPM：
  - 计算上限：
- 关键理由：
- 压价理由：
- 必须争取的权益：
- 最大风险：
- 还需要补充的数据：
```

For multiple creators, start with a comparison table:

```markdown
| 达人 | 决策 | 推荐价 | 最高价 | 合作形式 | 主要理由 | 风险 |
|---|---|---:|---:|---|---|---|
```

Then give compact cards only for finalists or unclear cases.

## Pricing Language

Use natural business Chinese. Examples:

- `可合作，但必须往 $X 压，最高不超过 $Y。`
- `先大刀砍到 $X，谈不下来就不要继续耗时间。`
- `报价明显超过按地区 CPM 算出的上限，建议只做低价测试。`
- `这个报价没有经济性，除非对方接受腰斩/打包权益，否则 Pass。`
- `如果能打包 YouTube + TikTok 90 天投流码，可以接受到 $Y。`
- `受众地区和内容垂直度都不支持这个报价，建议 Pass。`
- `历史 ROI 偏低，复投可以做，但必须降价、减少条数或加补发条件。`
