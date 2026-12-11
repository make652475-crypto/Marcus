---
name: creator-collab-video-analysis
description: Analyze creator collaboration, sponsored, affiliate, or product placement videos from a video link plus transcript/subtitle text and optional campaign performance metrics. Use when the user provides a YouTube/TikTok/Instagram video URL, transcript, captions, script, spoken text, views, likes, comments, CTR, registrations, paid users, ROI, CPA, or campaign results and asks to evaluate campaign performance, Hook type, story structure, storytelling quality, product proof moments, feature demonstrations, CTA strength, and creator business signals such as courses, community, newsletter, SaaS, consulting, agency, templates, digital products, membership, or e-commerce.
---

# Creator Collab Video Analysis

## Overview

Evaluate a creator collaboration video from public video context and transcript text. Focus on how the creator sells the story, proves the product, and signals commercial capability.

## Inputs

Expect one or more of:

- Video URL
- Subtitle/transcript text
- Creator/channel name
- Product name or campaign goal
- Campaign performance metrics:
  - Public video metrics: views, likes, comments
  - Internal conversion metrics from the approved PostHog dashboard only
  - Optional external cost inputs from the user: spend, payout, creator fee, CPA target
- Optional timestamps, screenshots, description, pinned comment, or landing page

If the transcript is missing, ask for it unless enough public video text is available. If the product name is unclear, infer cautiously and mark as `Unknown` when needed.

## Approved Conversion Data Source

Internal creator conversion data must be read only from this PostHog dashboard:

- Dashboard: `KOL Creator Conversion Performance`
- Dashboard ID: `1763704`
- Dashboard URL: `<configured-analytics-url>`
- Primary insight: `KOL Conversion Table - March 2026`
- Insight short ID: `z4qdoYpE`

Use the dashboard/insight result as the source of truth for:

- `allView`
- `registed`
- `new_registed`
- `paid_users`
- `total_amount`
- `total_orders`
- `visit_to_register_rate`
- `register_to_paid_rate`
- `arppu`
- first/repeat payment fields

Do not run new ad hoc SQL against raw PostHog tables to retrieve creator conversion data for this skill. Use `dashboard-get`, `dashboard-insights-run`, or `insight-query` against the approved dashboard/insight. If the dashboard is unavailable, say the conversion data is unavailable and ask the user to either restore dashboard access or paste the relevant dashboard row.

## Workflow

1. Identify the product and collaboration context:
   - Product/service being promoted
   - Whether it appears sponsored, affiliate, review, tutorial, or organic mention
   - CTA destination if visible
2. Analyze campaign performance:
   - Fetch public video metrics from the video page when possible: views, likes, comments.
   - Read internal conversion metrics only from the approved PostHog dashboard/insight.
   - Match the creator/campaign row by creator name, handle, `medium`, `utm_content`, platform, or any explicit UTM values provided by the user.
   - Normalize approved dashboard fields:
     - `allView` -> Views / landing-page visitors in PostHog attribution
     - `new_registed` -> Registrations
     - `paid_users` -> Paid Users
     - `total_amount` -> Paid Amount / Revenue
     - `visit_to_register_rate` -> dashboard registration rate
     - `register_to_paid_rate` -> dashboard paid conversion rate
     - `arppu` -> average revenue per paid user
   - Use user-provided spend, payout, creator fee, or CPA target only for cost/ROI calculations, not for replacing dashboard conversion metrics.
   - Calculate missing derived metrics only when enough inputs exist.
   - Rate overall performance from 1-5 stars using [references/rubric.md](references/rubric.md).
3. Analyze the opening hook:
   - Use the first 5-20 seconds or first transcript segment.
   - Select exactly one primary Hook type and optional secondary types.
   - Use [references/rubric.md](references/rubric.md) for definitions.
4. Map story structure:
   - Break the transcript into `Hook -> Setup/Problem -> Exploration/Demo -> Proof/Result -> Objection Handling -> CTA`.
   - Keep 4-6 beats. Use `Missing` if a beat does not exist.
5. Rate storytelling:
   - Give 1-5 stars.
   - Explain with evidence from the transcript, not generic taste.
6. Score Proof Moments:
   - Mark each proof item `Yes`, `No`, or `Partial`.
   - Only mark `Yes` if the transcript/video context clearly shows or states the proof.
   - Rate Proof Quality 1-5 stars.
7. Identify Business Signals:
   - Look for explicit mentions in transcript, description, creator bio, or video CTA.
   - Mark all matching signals and list evidence briefly.
8. Output the required template.

## Output Template

### 二、Campaign Performance（合作表现）

| 指标 | 数据 |
|---|---:|
| Views |  |
| Likes |  |
| Comments |  |
| CTR |  |
| Registrations |  |
| Paid Users |  |
| Paid Amount / Revenue |  |
| Spend / Cost |  |
| ROI |  |
| CPA |  |

**Overall Performance Rating（1-5）**

☆☆☆☆☆

一句话总结：

> 

### 六、Video Analysis（本次合作视频分析）

**Hook**

属于哪种？

| Hook Type | Match |
|---|---|
| Challenge | □ |
| Curiosity | □ |
| Business | □ |
| Make Money | □ |
| AI Capability | □ |
| Productivity | □ |
| Problem First | □ |
| Other | □ |

**Hook Summary：**

> 

**Story Structure**

请填写：

Hook  
↓  
Setup / Problem  
↓  
Demo / Exploration  
↓  
Proof / Result  
↓  
Objection Handling  
↓  
CTA

**Storytelling Rating**

☆☆☆☆☆

原因：

- 

### 七、Proof Moments（产品证明）

是否展示？

| 内容 | Yes / No |
|---|---|
| Deep Research |  |
| PRD |  |
| Race Mode |  |
| Live URL |  |
| Signup |  |
| Login |  |
| Dashboard |  |
| Database |  |
| Saved Data After Refresh |  |
| Admin Panel |  |
| Stripe Checkout |  |
| Test Payment |  |
| SEO Content |  |
| Google Ads |  |

**Proof Quality：**

☆☆☆☆☆

原因：

- 

### 八、Business Signals（商业能力）

达人是否拥有：

| Business Signal | Match |
|---|---|
| Course | □ |
| Community | □ |
| Newsletter | □ |
| SaaS | □ |
| Consulting | □ |
| Agency | □ |
| Templates | □ |
| Digital Products | □ |
| Membership | □ |
| E-commerce | □ |

其他：

- 

## Analysis Rules

- Prefer evidence from the transcript. Quote short phrases only when needed.
- Distinguish "mentioned" from "shown." Proof moments require a concrete demonstration, not just a claim.
- If the video is not a product collaboration, still analyze structure and business signals, then note `Collaboration Fit: unclear`.
- Do not invent product proof. Use `No` or `Unknown` when the transcript lacks evidence.
- Keep the final report concise; add an evidence table only when the user asks or the transcript is long/ambiguous.
- Use `Partial` in Proof Moments when the creator implies a feature but does not fully demonstrate it.
- If timestamps are provided, include them next to key beats and proof moments.
- Fetch public `Views`, `Likes`, and `Comments` from the video link when the platform exposes them. If the platform hides likes/comments or blocks access, mark as `Unknown` unless the user provides them.
- For internal conversion data, use only the approved PostHog dashboard/insight. Do not treat user-provided conversion numbers as verified unless they are explicitly copied from that dashboard.
- Do not call `execute-sql` or create new raw SQL queries for conversion metrics in this skill. The only allowed PostHog conversion sources are the approved dashboard and its saved insight.
- If CTR is missing but dashboard `allView` and public video views are available, calculate `allView / video views` and label it as `PostHog attributed click/view rate`.
- If CPA is missing but user-provided spend and dashboard registrations are available, calculate `spend / new_registed`; if spend and dashboard paid users are available and the user means paid-user CPA, label it clearly.
- If ROI is missing and revenue plus spend/cost are available, calculate ROI as `(revenue - spend) / spend`, and present both multiplier and percentage when useful.
- If ROI is provided by the user, preserve it as `User-provided ROI` but prefer recomputing from dashboard `total_amount` plus known spend when spend is available.
- If the dashboard returns multiple possible rows for a creator, show the candidates and ask which `medium/platform` row to use instead of merging silently.
- If only views/likes/comments are available, rate performance cautiously because conversion quality is unknown.
