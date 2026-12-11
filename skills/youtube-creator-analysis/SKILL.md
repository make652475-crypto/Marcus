---
name: youtube-creator-analysis
description: Analyze influencer and creator channels on YouTube, TikTok, or Instagram using a structured KOL content-distribution framework. Use when the user provides creator/channel/profile links or asks to evaluate creator positioning, basic information, followers, average views, engagement rate, recent-video content mix, Content DNA, AI/business/startup/productivity categories, sponsorship fit, or whether a creator is suitable for campaign outreach. Also use for Atoms/MGX/Vibe Business influencer fit, AI website builder campaigns, one-person business positioning, creator expansion pools, and agency shortlist review.
---

# YouTube Creator Analysis

## Overview

Analyze creator channels from public data and produce a concise KOL profile covering Basic Information, Creator Positioning, and Content DNA. Prefer platform-native public data or official APIs when available; if a field is unavailable, mark it as `Unknown` and explain the limitation briefly.

## Workflow

1. Collect public channel/profile data:
   - Use the provided channel/profile URL as the canonical source.
   - For YouTube, inspect public channel pages, RSS/metadata, or YouTube Data API if available.
   - Capture at least the latest 20 public videos/posts when visible. If fewer are visible, use all available items and state the sample size.
2. Extract core metrics:
   - Creator name, platform, country, primary language, followers/subscribers.
   - Recent-video views and average views from the analyzed sample.
   - Engagement rate only when enough public likes/comments/views are available. Otherwise mark `Unknown`.
3. Classify each recent item:
   - Use title, description, tags, thumbnail text, transcript, captions, and comments when available.
   - Use the taxonomy in [references/taxonomy.md](references/taxonomy.md).
   - Assign one primary content type per item; add secondary tags when useful.
4. Check for inflated traffic or low-quality audience risk:
   - Read the Fraud / Inflated Traffic Checks section in [references/taxonomy.md](references/taxonomy.md).
   - Compare view counts against likes, comments, subscriber count, topic fit, and recent historical trend.
   - When evaluating paid sponsorships, inspect prior sponsored videos when visible and summarize sponsor-performance risk.
   - Do not claim fake traffic as fact from public data alone; label findings as risk signals or anomalies.
5. Evaluate brand/product fit:
   - If the campaign is for Atoms, MGX, AI website building, Vibe Business, one-person business, AI business launch, or AI full-stack app generation, read [references/atoms-influencer-positioning.md](references/atoms-influencer-positioning.md).
   - Judge whether the creator can credibly explain an `idea -> research -> build -> backend -> payments -> growth -> revenue` workflow, not just a UI or tool list.
   - Distinguish core-fit creators from expansion-pool creators and recommend the right script angle.
6. Build positioning:
   - Select all matching identity checkboxes from the Creator Positioning list.
   - Write a one-sentence positioning summary in business language.
7. Produce the final report in the required template below.

## Output Template

### 一、Basic Information（基础信息）

| 项目 | 内容 |
|---|---|
| Creator Name |  |
| Platform | YouTube / TikTok / Instagram |
| Country |  |
| Primary Language |  |
| Followers |  |
| Avg. Views |  |
| Engagement Rate |  |

Add a short `Data Notes` line below the table when metrics are estimated, unavailable, or based on a limited sample.

### 四、Creator Positioning（达人定位）

达人主要身份：

| Positioning | Match |
|---|---|
| AI Creator | □ |
| AI Coding | □ |
| SaaS | □ |
| Startup | □ |
| Business | □ |
| Productivity | □ |
| Automation | □ |
| No-Code | □ |
| Marketing | □ |
| E-commerce | □ |
| Creator Economy | □ |
| Consultant | □ |
| Agency | □ |
| Freelancer | □ |
| Developer | □ |
| Other | □ |

一句话总结达人定位：

> 

### 五、Content DNA（内容画像）

最近20条视频主要内容：

| 内容类型 | 占比 |
|---|---:|
| AI Tools |  |
| Business |  |
| Startup |  |
| Automation |  |
| Tutorials |  |
| Case Study |  |
| Workflow |  |
| News |  |
| Coding |  |
| Other |  |

频道内容核心：

- 

### 六、Fraud / Inflated Traffic Check（假量/水分风险）

| Check | Finding |
|---|---|
| View vs. likes/comments anomaly |  |
| Comment quality |  |
| Mechanical view stability |  |
| Subscriber/view mismatch |  |
| Topic-performance fit |  |
| Engagement trend |  |
| Sponsored-video performance |  |

Risk level: Low / Medium / High

Decision note:

- 

## Analysis Rules

- Keep the report compact and decision-oriented.
- Do not overclaim demographics, revenue, or private analytics. Public channel data cannot reveal true audience geography, retention, revenue, or conversion performance.
- Do not accuse a creator of fake traffic unless there is direct evidence. Public YouTube metrics support risk screening, not proof.
- If the platform page locale changes number/date text, normalize it in the final report when possible.
- If content categories overlap, classify by the main viewer promise:
  - "How to use tool X" -> `Tutorials` plus `AI Tools` when relevant.
  - "I built/launched/copied/tested X" -> `Case Study`.
  - "Make money/business idea/online business" -> `Business` or `Startup`.
  - "Automated process/agents/workflow" -> `Automation` or `Workflow`.
- Include a small evidence table when useful: title, views, published time, assigned category.
- For campaign evaluation, add a brief `Brand Fit` section when the user asks, the product/category is known, or pricing is provided.
