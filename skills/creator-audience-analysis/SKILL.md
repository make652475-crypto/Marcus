---
name: creator-audience-analysis
description: Analyze creator audience profiles from Modash reports, HypeAuditor exports, analytics PDFs/screenshots, channel links, recent content, comments, and product context. Use when the user asks for audience geography, language, age, gender, audience type, buyer persona, founder/entrepreneur/developer/marketer fit, or audience purchase intent for creator/KOL collaboration decisions.
---

# Creator Audience Analysis

## Overview

Produce a structured audience profile for creator/KOL evaluation. Treat analytics reports as hard data and content/comment analysis as inference. Never present inferred demographics as verified audience analytics.

## Inputs

Use any available inputs:

- Modash/HypeAuditor/analytics PDF, screenshot, CSV, or text export
- Creator channel/profile URL
- Recent video/post titles, transcripts, or comments
- Product/category being promoted
- User-provided target market or campaign goal

If the user provides a Modash-style PDF, extract text first. Use screenshots/visual reading only when text extraction fails.

## Data Priority

1. First-party or third-party audience report fields: country, language, age, gender, authenticity, interests.
2. Platform public metrics: followers, views, comments, content language.
3. Recent content topics and CTAs.
4. Comment language, questions, and pain points.
5. Inference from niche and product-market fit.

Label output confidence:

- `Verified`: directly from analytics/report data.
- `Inferred`: reasoned from public content/comments.
- `Unknown`: insufficient evidence.

## Workflow

1. Extract audience data:
   - Geography by country/region and percentage.
   - Audience language and percentage.
   - Age distribution.
   - Gender if available, even if not requested.
   - Engagement/follower metrics if present.
2. Determine audience type:
   - Use content themes, creator positioning, comments, CTAs, and product category.
   - Select all matching types, but identify the most important 1-3.
   - Use [references/rubric.md](references/rubric.md).
3. Estimate purchase intent:
   - Score 1-5 stars based on pain intensity, budget, buying trigger, content actionability, and product fit.
   - Explain why using evidence.
4. Produce the required Chinese template.

## Output Template

### 三、Audience Analysis（受众画像）

**Audience Analysis Rating：** ☆☆☆☆☆

**Audience Geography**

| Country / Region | Share | Source |
|---|---:|---|
|  |  | Verified / Inferred / Unknown |

**Audience Language**

| Language | Share | Source |
|---|---:|---|
|  |  | Verified / Inferred / Unknown |

**Audience Age**

| Age | Match |
|---|---|
| 13-17 | □ |
| 18-24 | □ |
| 25-34 | □ |
| 35-44 | □ |
| 45+ | □ |

**Atoms age gates**

| Gate | Result |
|---|---|
| 13-24 combined share | Verified / Inferred / Unknown |
| 25-45 target match | Verified / Inferred / Unknown |

If exact percentages are available, include them in parentheses after the checked age groups. Do not treat an `18-25` bucket as `18-24`, an `under18` bucket as exact `13-17`, or a `25-45` bucket as exact `25-44`. If the source cannot isolate 13-24, record the gate as `Unknown` and request a report with compatible buckets rather than inferring it.

**Audience Type（最重要）**

请选择最符合的：

| Type | Match |
|---|---|
| Founder | □ |
| Entrepreneur | □ |
| Solopreneur | □ |
| Freelancer | □ |
| Agency Owner | □ |
| Developer | □ |
| Marketer | □ |
| Small Business Owner | □ |
| Student | □ |
| Enterprise Employee | □ |
| Other | □ |

**Audience Purchase Intent**

☆☆☆☆☆

为什么？

- 

**受众画像一句话总结：**

> 

## Analysis Rules

- Use report percentages exactly when available.
- If the report says "France 53.43%", output exactly `France 53.43%`.
- If geography/language/age is inferred, label it `Inferred`; do not use fake precision.
- Audience Type is usually inferred; cite content/creator evidence.
- Purchase Intent must consider the promoted product. If no product is provided, score general buying intent for the creator's niche and say so.
- A high-engagement audience is not automatically high purchase intent; connect intent to pain point, budget, urgency, and product fit.
- Keep the output concise but include enough evidence to defend each checked audience type.
