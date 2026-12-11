---
name: creator-video-reinvestment-review
description: Review published creator/KOL sponsored videos to judge whether weak or moderate conversion can be improved and whether the creator deserves reinvestment. Use when the user provides a video, transcript, subtitles, timeline, campaign metrics, creator fee, or a human visual/presentation review and asks for post-campaign content diagnosis, pacing analysis, conversion-potential scoring, optimization advice, retest conditions, or a repurchase/pass decision. Separates human review of visuals and delivery from machine review of transcript and timeline.
---

# Creator Video Reinvestment Review

## Purpose

Determine whether a creator's collaboration video failed because of fixable execution or because the audience/creator lacks conversion potential. Produce a decision: `复投`, `优化后低价复测`, `暂缓补证`, or `Pass`.

This is a post-campaign decision skill. Use `creator-collab-video-analysis` for a general collaboration-video report; use this skill when the central question is whether optimization can unlock conversion and justify another investment.

## North Star

Answer this question before judging price or historical ROI:

> Can this creator generate materially better conversion if the video content, case, proof, pacing, and CTA are redesigned?

Treat the published video as one execution, not as the creator's fixed ceiling. Use current campaign economics to set the next test price and stop-loss, not to automatically reject creator potential.

Separate two conclusions:

1. `Optimization Potential`: whether the creator and audience can convert under a stronger execution.
2. `Investment Decision`: whether to retest, at what price, and under which content requirements.

A campaign may have poor ROI but high optimization potential when the creator has persuasive delivery, relevant audience intent, meaningful clicks/registrations, and clearly replaceable content defects. Conversely, good historical ROI does not prove repeatability when conversion comes from an outlier payment or weak attribution.

## Inputs

Collect whatever is available:

- Video URL and platform
- Timestamped transcript, subtitles, or spoken text
- Video duration and timeline
- Human review from the user
- Views, clicks, registrations, paid users, revenue, creator fee, ROI, CPA
- Original brief, CTA, landing page, or discount offer
- Previous collaborations with the same creator

Never treat missing evidence as a negative fact. Mark it `待补充`.

## Two-Lane Review

Keep the two reviews separate until final synthesis.

### Human Review

Ask the user to assess only what requires direct visual or qualitative judgment:

1. 画面是否清晰、真实、能看懂产品操作
2. 达人讲解是否自然、有说服力，而非念稿
3. 产品是否被真正操作，而非只放 B-roll 或口播
4. 成果展示是否可信、是否能激发“我也想做到”
5. 品牌露出、字幕、录屏、镜头切换是否影响理解
6. 达人与产品的兴奋度和信任感

Accept short notes instead of requiring a form. Normalize them into 0-5 scores using [references/scoring-rubric.md](references/scoring-rubric.md).

### Machine Review

Analyze only evidence available from transcript, subtitles, timestamps, description, CTA, and metrics:

- Opening hook strength in the first 5-20 seconds
- Audience pain/desire activation before product introduction
- Product entry timing and narrative relevance
- Information density and pacing by segment
- Demonstration specificity
- Proof chain from claim to action to visible result
- Objection handling
- CTA clarity, urgency, and continuity with the promise
- Long setup, repeated explanation, abrupt sponsor insertion, dead sections

Do not claim to judge facial expression, visual quality, screen legibility, or delivery energy unless the user supplies a human review or screenshots.

## Workflow

1. Establish the business result.
   - Calculate ROI, cost per registration, cost per paid user, click-to-register, and register-to-paid when inputs allow.
   - Distinguish public views from attributed landing-page visits.
   - Label all user-provided campaign metrics as user-provided unless verified through an approved source.
2. Build the timeline.
   - Divide the video into `Hook -> Need/Pain -> Product Entry -> Demo -> Proof -> CTA`.
   - Record start/end time, duration share, purpose, and likely conversion effect.
   - For videos longer than 8 minutes, flag any uninterrupted section over 90 seconds that adds no new problem, proof, demonstration, or decision reason.
3. Score the machine-review dimensions with [references/scoring-rubric.md](references/scoring-rubric.md).
4. Normalize the user's human-review notes into the human scorecard.
5. Diagnose the failure type:
   - `Execution-limited`: audience intent appears suitable, but hook, pacing, proof, offer, or CTA is weak.
   - `Distribution-limited`: content may be sound but reach is too low or poorly distributed.
   - `Audience-limited`: viewers consume the topic but show weak need, purchase intent, or product-category fit.
   - `Product/offer-limited`: audience understands the need but the demo, price, landing page, or offer does not close it.
   - `Measurement-limited`: attribution or sample size is insufficient.
6. Estimate optimization potential.
   - Separate `current execution quality` from `recoverable conversion potential`.
   - Run a counterfactual review: replace the case, strengthen the hook, move proof earlier, shorten dead sections, and sharpen the CTA. Judge whether these changes plausibly improve clicks, registrations, and paid conversion.
   - Look for creator assets that survive the bad execution: delivery energy, credibility, audience trust, ability to explain, native business framing, and evidence of audience action.
   - Treat clicks and registrations as evidence of latent demand even when paid revenue is weak. Diagnose whether the lower-funnel weakness came from the case, promise, landing-page continuity, offer, or audience mismatch.
   - Name the exact changes that could plausibly improve conversion.
   - Do not assume editing alone can fix audience mismatch.
7. Apply the reinvestment decision matrix.

## Decision Matrix

- `复投`: Total >= 80, no fatal audience-fit issue, and conversion economics are acceptable or clearly trending toward target.
- `优化后低价复测`: Total 65-79, recoverable-potential score >= 70, and weaknesses are specific and controllable.
- `暂缓补证`: Total 50-64 or essential human/metric evidence is missing.
- `Pass`: Total < 50, or strong evidence of audience mismatch, low trust, non-fixable delivery weakness, repeated failed tests, or uneconomic conversion after reasonable optimization.

Override numeric scores when evidence is decisive. A high-quality video with fundamentally poor audience fit is still `Pass`. A poor-ROI video with strong creator delivery, relevant audience action, and clearly fixable execution may deserve an optimized low-cost retest. Do not require the next test to close the entire historical revenue gap; require a credible learning objective and controlled downside.

For a retest, set:

- Maximum fee based on target CPA/ROI and conservative expected conversions
- Required script and timeline changes
- Required proof moments
- Required CTA and tracking setup
- Success threshold and stop-loss rule

## Output

### 结论

**优化潜力：** 高 / 中 / 低  
**投资决策：** 复投 / 优化后低价复测 / 暂缓补证 / Pass  
**总分：** X/100  
**一句话判断：**

### 1. 生意结果

| 指标 | 结果 | 判断 |
|---|---:|---|
| 合作成本 |  |  |
| Views / Attributed Visits |  |  |
| Registrations |  |  |
| Paid Users |  |  |
| Revenue |  |  |
| ROI / CPA |  |  |

### 2. Timeline 与节奏

| 时间 | 内容作用 | 节奏判断 | 对转化的影响 |
|---|---|---|---|
|  |  |  |  |

### 3. 机器审核

| 维度 | 分数 | 字幕/Timeline 证据 | 优化建议 |
|---|---:|---|---|
| Hook | /5 |  |  |
| 需求唤醒 | /5 |  |  |
| 产品进入 | /5 |  |  |
| Demo | /5 |  |  |
| Proof | /5 |  |  |
| 节奏 | /5 |  |  |
| CTA | /5 |  |  |

### 4. 人工审核

| 维度 | 分数 | 用户观察 |
|---|---:|---|
| 画面可理解性 | /5 |  |
| 讲解感染力 | /5 |  |
| 操作真实性 | /5 |  |
| 成果可信度 | /5 |  |
| 品牌观感 | /5 |  |

If no human review exists, write `待人审` and cap the conclusion at `机器初审：建议进入/不进入人工复核`, not a final reinvestment approval.

### 5. 失败原因与可修复性

**主要类型：** Execution / Distribution / Audience / Product-Offer / Measurement  
**可修复项：**
- 

**不可修复或高风险项：**
- 

**达人仍然具备的转化资产：**
- 

**优化后的合理增量判断：**
- 

### 6. 下一轮方案

- 必改 Hook：
- 必改 Timeline：
- 必须展示的 Proof：
- CTA：
- 最高可接受报价：
- 成功阈值：
- Stop-loss：

## Guardrails

- Separate content quality from creator value and audience fit.
- Never use poor historical ROI as the sole reason to label optimization potential low.
- Judge the creator's transferable conversion assets separately from the weakness of the chosen case.
- Use campaign economics primarily to size the retest and define stop-loss.
- Do not infer visual facts from subtitles.
- Do not overvalue likes/comments when paid conversion data exists.
- Treat one campaign as directional unless the sample is large enough.
- Do not recommend reinvestment solely because the video is well produced.
- Explain every score with timestamped evidence when timestamps exist.
- Avoid fake-traffic accusations; describe anomalies and evidence gaps.
- State whether the recommendation is final, conditional, or machine-only.
