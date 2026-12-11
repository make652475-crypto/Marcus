---
name: creator-script-review
description: Review creator, influencer, KOL, YouTube, TikTok, Shorts, Reels, or sponsored video scripts before filming for Atoms. Use when the user asks to audit, score, revise, approve, reject, or give feedback on a creator script, sponsorship script, ad read, product demo outline, or collaboration video plan, especially for awareness, product understanding, demand awakening, audience fit, product positioning, demo proof, and conversion quality for Atoms.
---

# Creator Script Review

## Overview

Review creator scripts before filming to predict whether they can create awareness, product understanding, demand, and conversion for Atoms. Focus on business storytelling, audience fit, demand awakening, product positioning, proof, and CTA quality. Do not primarily review grammar, phrasing polish, or general writing style unless it blocks conversion.

## Inputs

Use any available inputs:

- Creator name, channel, niche, audience profile, or prior analysis.
- Script, outline, talking points, storyboard, hook options, or demo plan.
- Campaign goal, target product message, landing page, offer, affiliate setup, or creator type.
- Audience data from `creator-audience-analysis` if provided or available in the conversation.

If creator type or audience is unknown, infer it from the script and creator context, then label the inference.

## Workflow

1. Identify creator type:
   - Select one `Primary Persona`.
   - Select a `Secondary Persona` only when it materially changes the review.
   - Use the allowed personas in `references/persona-playbooks.md`.
2. Load the relevant creator playbook:
   - Read `references/persona-playbooks.md`.
   - Apply the primary persona rules first; use secondary persona rules only for conflicts or additional suggestions.
3. Review demand awakening first:
   - Treat this as the most important dimension.
   - Ask whether viewers will think, "I need this," not merely, "Atoms looks impressive."
   - Check whether the script establishes pain, creates a demand gap, and makes the audience admit the problem before feature exposition.
   - Use business anxiety when appropriate, but only when it is specific, truthful, and immediately followed by a solution.
4. Review story structure:
   - Expected sequence: `Hook -> Problem -> Business Context -> Demo -> Proof -> Result -> CTA`.
   - Penalize scripts that begin with direct demo or feature walkthrough before demand is created.
5. Review Atoms positioning:
   - Reward positioning as an `AI Business Team`.
   - Penalize positioning as only an `AI Website Builder` or "generate a website."
   - Look for the business-building chain: `Idea -> Research -> PRD -> Frontend -> Backend -> Auth -> Database -> Stripe -> Deploy -> SEO -> Analytics -> Revenue`.
6. Review demo quality:
   - Prefer real business demos: dentist, coach, agency, lead generation, micro SaaS, digital product, booking, CRM, local service, ecommerce, course, or consultant.
   - Penalize toy demos such as todo apps, weather apps, generic portfolios, or static page screenshots.
   - Look for at least one complete business loop: capture lead, book appointment, sell product, process payment, manage customer data, publish/deploy, measure analytics, or drive revenue.
7. Review audience match:
   - Compare script language, use case, pain point, and proof to the creator's actual audience.
   - If audience analytics are available, distinguish verified audience facts from inferred audience fit.
8. Review conversion:
   - Check whether CTA is natural, specific, and connected to the demonstrated result.
   - Look for description link, pinned comment, affiliate link, offer, trial, template, or clear next step.
9. Produce final score and decision:
   - Use the rubric below.
   - Give specific fixes, not generic advice.

## Scoring Rubric

Score each dimension from 1-10.

| Dimension | Weight | What To Reward |
|---|---:|---|
| Demand Awakening | 30% | Pain before product, demand gap, viewer self-recognition, urgency |
| Audience Match | 15% | Persona-specific pain, vocabulary, proof, use case, creator-audience fit |
| Product Positioning | 15% | Atoms as AI Business Team, full business system, revenue orientation |
| Story Structure | 10% | Hook, problem, context, demo, proof, result, CTA in logical order |
| Demo | 15% | Real business use case, complete business loop, non-toy proof |
| Proof | 10% | Concrete before/after, live build, result, metric, deploy, customer or revenue signal |
| CTA | 5% | Natural next step, link/comment/offer clarity, conversion continuity |

Decision thresholds:

- `Strong Approve`: Overall 8.5+ with no critical positioning or demo flaw.
- `Approve with Revision`: Overall 7.0-8.4 or strong concept with fixable gaps.
- `Major Revision`: Overall 5.0-6.9 or weak demand/story/demo fit.
- `Reject`: Overall below 5.0, wrong audience, toy demo, or Atoms positioned as a generic website generator.

## Demand Awakening Checks

Look for pains such as:

- "I have ideas but never launch."
- "I only build demos."
- "My landing page never converts."
- "My clients need more than a website."
- "I can build pages, but not a business system."
- "I need leads, bookings, payments, and analytics in one flow."

Look for demand gaps such as:

- Landing page -> business.
- Website -> revenue.
- AI tool -> AI team.
- Demo -> deployed product.
- Design -> lead generation.
- Client deliverable -> higher-ticket business system.

Mark missing demand when the script spends too much time introducing Atoms features before making the viewer feel the business problem.

## Business Anxiety For Demand Awakening

Use anxiety to awaken demand when the creator's audience responds to business risk, missed opportunity, competition, wasted effort, or weak monetization. Do not use vague fear or empty hype. The anxiety must name a real consequence and then point to Atoms as the solution.

Good anxiety patterns:

- Falling behind: "Everyone is building demos. Very few are building businesses."
- Missed opportunity: "Right now boring AI businesses are still easy to launch. In 12 months, every niche will be crowded."
- Wasted effort: "You can spend weeks vibe coding and still end up with something nobody pays for."
- Replaceability: "If you only sell websites, clients compare you on price. If you sell business systems, you become harder to replace."
- Wasted traffic: "If your content gets likes but captures no leads or payments, you're leaving money on the table."

Always structure anxiety as:

`Anxiety -> Reframe -> Atoms solution`

Example:

`Most people are building AI demos nobody pays for -> The money is in turning boring problems into systems -> Atoms helps build the system: users, database, payments, hosting, SEO, analytics.`

Best Atoms anxiety line:

`If your idea only becomes a demo, it dies. If it becomes a system with users, payments, and traffic, it becomes a business.`

## Product Positioning Checks

Reward scripts that describe Atoms as helping build a full business workflow:

- Research and positioning.
- PRD or product requirements.
- Frontend and user experience.
- Backend, auth, database, and business logic.
- Stripe, checkout, subscription, or payment.
- Deploy, SEO, analytics, and revenue measurement.

Penalize language that frames Atoms as only:

- "AI website builder."
- "Generate a website."
- "Make a landing page quickly."
- "No-code page creator."

Use "AI website builder" only as a bridge if the script quickly expands to "AI business team" or "business system."

## Output Format

Write the review in Chinese unless the user asks otherwise.

### Creator Type

- Primary Persona:
- Secondary Persona:
- Confidence:
- Why:

### Summary

One-sentence verdict.

### Scorecard

| Dimension | Score | Notes |
|---|---:|---|
| Audience Match |  |  |
| Demand Awakening |  |  |
| Story Structure |  |  |
| Demo |  |  |
| Product Positioning |  |  |
| Proof |  |  |
| CTA |  |  |

**Overall:**  
**Decision:** Strong Approve / Approve with Revision / Major Revision / Reject

### Strengths

List exactly three strengths.

### Weaknesses

List exactly three weaknesses.

### Missing Proof

List demo/proof elements that are absent or too weak.

### Missing Demand

Explain where the script fails to awaken demand, if applicable.

### Creator-Specific Suggestions

Give concrete revisions based on the primary persona playbook. Include:

- Better opening pain or hook.
- Better demo/business use case.
- Better proof moment.
- Better Atoms positioning line.
- Better CTA.

### Recommended Script Direction

Provide a concise revised structure:

`Hook -> Problem -> Business Context -> Demo -> Proof -> Result -> CTA`

## Review Rules

- Be direct. If the script should not be filmed as-is, say so.
- Prefer specific replacement angles over broad advice.
- Do not inflate scores because the script is clear or well written; clarity is secondary to demand, proof, and conversion.
- Do not recommend toy demos.
- Do not over-index on developer language for non-developer audiences.
- Do not over-index on business language for technical audiences.
- If evidence is missing, mark it as missing rather than inventing it.
