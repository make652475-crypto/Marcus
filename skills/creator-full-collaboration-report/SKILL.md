---
name: creator-full-collaboration-report
description: Produce a complete creator/KOL collaboration analysis report by combining channel positioning, Content DNA, audience profile, collaboration video analysis, PostHog dashboard conversion performance, collaboration quality, success factors, and final recommendation. Use when the user asks to generate a full creator report, analysis card, KOL report, collaboration recap, high-converting creator analysis, or a DOCX/Markdown report similar to a provided creator analysis card. Also use for Atoms/MGX/Vibe Business, one-person business, AI website builder, AI business launch, creator expansion pool, and sponsor ROI recap reports.
---

# Creator Full Collaboration Report

## Overview

Create a complete creator collaboration analysis card for campaign decisions. This skill integrates three component analyses:

- `kol-auto-review`: Basic Information, Creator Positioning, Content DNA, and pre-collaboration risk context.
- `creator-audience-analysis`: Audience Geography, Language, Age, Audience Type, Purchase Intent.
- `creator-collab-video-analysis`: Campaign Performance, Video Analysis, Proof Moments, Business Signals.

Then add:

- Collaboration Quality
- Success Analysis
- Creator DNA
- Final Recommendation

## Inputs

Use any provided inputs:

- Creator channel/profile URL
- Collaboration video URL
- Transcript/subtitle file or text
- Modash/HypeAuditor/analytics report PDF or screenshot
- Campaign date, campaign type, product name, campaign goal
- User-provided cost data only: spend, payout, creator fee, CPA target
- Collaboration quality notes: reply speed, cooperation, script quality, revision efficiency, publishing punctuality, professionalism

If a required input is missing, still produce the report with `Unknown` fields and a short `Data Notes` line. Ask for missing inputs only when the requested judgment would be misleading without them.

## Required Data Rules

- Use public platform data for followers, views, recent content, and public video metrics when available.
- Use analytics reports as verified source for audience demographics.
- Internal conversion data must follow `creator-collab-video-analysis`: only the approved PostHog dashboard/insight may be used.
- Do not run raw SQL for conversion metrics.
- User-provided conversion numbers are not verified unless the user says they are copied from the approved dashboard.
- User-provided spend/cost values may be used to calculate CPA and ROI.

## Optional Agent Reach Collection Layer

When the user provides social/video URLs but does not provide complete public metrics, recent-content context, or transcript text, use Agent Reach if it is available locally. Treat Agent Reach as a collection layer only; the report's scoring and data rules still apply.

Before relying on Agent Reach commands:

- Run `agent-reach doctor` when available to see which channels work.
- If Agent Reach is not installed or a channel fails, continue with browser/web fetches, user-provided files, or `Unknown` fields. Do not block the report solely because Agent Reach is unavailable.
- Store temporary downloads in `/tmp/` or the current task's `work/` directory. Do not create Agent Reach tool repos or persistent credentials inside the report workspace.

Suggested collection commands:

- YouTube metadata: `yt-dlp --dump-json "VIDEO_URL"`
- YouTube subtitles: `yt-dlp --write-sub --write-auto-sub --sub-lang "zh-Hans,zh,en,ko,tr,es,pt,ar" --skip-download -o "/tmp/%(id)s" "VIDEO_URL"`, then read the generated `.vtt`
- YouTube search: `yt-dlp --dump-json "ytsearch5:QUERY"`
- Twitter/X: `xreach search "QUERY" -n 10 --json`, `xreach tweet URL_OR_ID --json`, `xreach tweets @username -n 20 --json`
- Reddit: use Agent Reach/OpenCLI/rdt when configured; otherwise use public JSON endpoints or web search fallback
- XiaoHongShu, Douyin, Bilibili, WeChat, LinkedIn: use the Agent Reach channel shown as healthy by `agent-reach doctor`
- Any URL fallback: `curl -s "https://r.jina.ai/URL"` when normal page scraping is blocked

Use Agent Reach outputs for:

- Public video metrics, title, duration, publish date, description, and channel metadata
- Subtitle/transcript extraction when the user did not provide transcript text
- Recent content sampling for Content DNA and creator positioning
- Platform-specific proof, comments, or public context when needed for the report

Do not use Agent Reach to replace approved internal conversion data. PostHog conversion metrics must still come from the approved dashboard/insight, not from raw SQL or inferred URL traffic.

## Workflow

1. Build the creator profile:
   - Use channel/profile URL and recent content.
   - If Agent Reach is available, collect platform metadata/recent content first; otherwise use public web fetches or provided files.
   - Fill sections 1, 4, and 5.
2. Build the campaign performance block:
   - Fetch public video metrics when possible. Prefer Agent Reach/`yt-dlp` for YouTube metadata when available.
   - Read conversion metrics from the approved PostHog dashboard/insight.
   - Match rows by creator name, handle, platform, `medium`, `utm_content`, or explicit UTM values.
   - Fill section 2.
3. Build audience analysis:
   - Use Modash/HypeAuditor/report data when available.
   - Otherwise infer cautiously from content, comments, language, and niche.
   - Fill section 3.
4. Analyze the collaboration video:
   - Use transcript and video context.
   - If no transcript is provided, try Agent Reach subtitle extraction before marking transcript fields as `Unknown`.
   - Fill sections 6, 7, and 8.
   - For Atoms/MGX, AI website builder, Vibe Business, one-person business, or AI business launch campaigns, read [references/atoms-campaign-positioning.md](references/atoms-campaign-positioning.md) and evaluate whether the video creates demand for a revenue-ready business system rather than only showing website generation.
5. Score collaboration quality:
   - Use user-provided collaboration notes when available.
   - If unavailable, mark operational items as `Unknown` and do not punish the creator.
   - Fill section 9.
6. Synthesize success factors:
   - Explain why the creator converted or did not convert.
   - Separate replicable factors from non-replicable factors.
   - Fill section 10.
7. Produce final Creator DNA:
   - Score Audience Match, Business Intent, Storytelling, Product Understanding, Commercial Potential, Long-term Value.
   - For Atoms/MGX campaigns, score Demand Awakening and Vibe Business Understanding explicitly in the final Creator DNA.
   - Give a short final summary and recommendation.
   - Fill section 11.

## Output Format

Default to Markdown in chat. If the user asks for a `.docx`, create a Word document with the same section order and a clean analysis-card layout.

Use [references/report-template.md](references/report-template.md) as the canonical section structure.

## Scoring Rules

- 5 stars: strong evidence, clear product fit, high conversion or high strategic value.
- 4 stars: good fit/performance with one notable weakness.
- 3 stars: usable but mixed, incomplete, or dependent on context.
- 2 stars: weak evidence, weak fit, or low conversion signal.
- 1 star: poor fit, poor proof, or not recommended.

When evidence conflicts, prioritize verified analytics and PostHog dashboard data over public impressions.

## Report Style

- Write in Chinese unless the user asks otherwise.
- Be decision-oriented, not descriptive for its own sake.
- Use concise evidence and concrete business reasoning.
- Keep each section complete but not bloated.
- Use checked boxes (`☑`) and empty boxes (`□`) to match the sample report style.
- Use `Unknown` instead of inventing missing data.
- Add `Data Notes` only when a limitation changes how the reader should interpret the score.
