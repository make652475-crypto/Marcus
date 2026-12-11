# Fixed Atoms creator-operations rules

## Evidence and identity

- Bind every metric to one identity tuple: creator name/handle, platform, homepage URL, source report, quote source, and institution if supplied.
- Never transplant demographics, fake-follower rate, views, price, or conclusion from another creator.
- Treat analytics/report percentages as `Verified`; treat public content, comments, inferred country, audience type, and buyer intent as `Inferred`; use `Unknown` when evidence is absent.
- Do not claim commercial conversion, paid users, ROI, or purchase intent from views/likes/comments alone. Public fit is a hypothesis until backend or campaign evidence exists.

## Campaign gates

- Use the current campaign's explicit target audiences, excluded countries, age rules, supported formats, and minimum performance. Treat a required but unavailable metric as missing evidence.
- Verify the creator identity, channel, and format before interpreting thresholds or recommending a deal.

## Mandatory traffic-quality review

Always check traffic before a positive decision or submission.

1. Sample the latest 10-20 comparable posts/videos, prioritizing the latest 30-90 days.
2. Record median views; use trimmed average only as a secondary measure.
3. Compare views with likes, comments, shares, follower count, posting dates, and content type.
4. Inspect distribution for extreme outliers, mechanically similar plateaus, abrupt spikes, persistent low-comment/high-view posts, and severe follower/recent-reach inversion.
5. Read visible comments. Repeated generic praise, unrelated comments, keyword-only prompts, auto-DM/resource comments, comments repeatedly exceeding likes, or obvious templating are risk signals.
6. Compare sponsored and organic posts. Material sponsor drop must be stated.
7. Use Modash/HypeAuditor authenticity and fake-follower percentages exactly when available; do not round them into a more favorable conclusion.

Interpretation rules:

- High views alone are not proof of fake traffic.
- Low views relative to followers may indicate account decay or inactive followers, not necessarily bought views.
- Stable views are suspicious only when combined with weak or mechanically repeated interactions.
- A missing comment sample or missing likes means the reviewer cannot assign `风险小`.
- Use `风险大`, `风险中`, `风险小`, or `无法判断，待补证据`. Missing proof alone is `无法判断，待补证据`; use `风险中` only for mixed signals or material anomalies. Explain the observable signal; avoid unsupported fraud accusations.
- Do not preserve a creator as `待定备选` merely because the topic fits when interaction quality triggers a direct rejection gate.

## Initial sourcing-sheet status

- Highest allowed initial status: `待定备选`.
- Never write `合作`, `确认可合作`, `合作完成`, or `需砍价` during initial review.
- Use `不合作` when a hard gate is met; put the most important reason in the brand note, preferably within eight Chinese characters.
- `待定备选` is for creators who are worth a later audit, price negotiation, or final selection. It is not final approval.

## Formal Feishu submission

Use the submission table supplied for the current campaign and verify its fields and view.

Trigger only when the current user explicitly says `提报`, `填写`, `填入新达人价格审核表`, or asks to add the creator to the `新达人价格审核表`. A generic `填入` request alone is not authorization for a new record; a review alone never authorizes a record.

Target table:



Required procedure:

1. Use `lark-cli` with user identity.
2. Resolve the wiki/Base URL and inspect the live fields.
3. Search creator name, handle, and homepage for duplicates.
4. Use only the institution specified in the current task; never infer it.
5. Leave the initial quote blank when no reliable quote exists. Convert a reliable foreign-currency quote to USD only with a current rate and preserve the original quote/rate basis in working notes.
6. Create one record and run `record-get` on that exact record.
7. Report `已写入`, institution, quote, and the read-back result. A text-only draft is not a completed submission.
8. Do not backfill historical creators unless the user explicitly requests them again.

Use exactly one vertical:

`General AI`, `AI Tools`, `Vibe Coding`, `AI Video`, `AI Coding`, `AI Tech`, `AI Business`, `AI Make Money`, `Entrepreneurship`, `Coding Tutorial`, `Developer Lifestyle`, `AI News`, `AI Agent`, `AI Workflow`, `No Code`, `Web Developer`, `Tech`, `Designer`, `E-commerce`, `AI & Finance`, `3D Printing`, `Startup`, `Internet`, `SEO`.

`提报人备注` must contain exactly four lines and nothing else:

```text
地区：<一个国家>
假量：风险大/风险中/风险小
垂类：<一个规范类目>
人群：2分/3分
```

- Female-heavy audience or high combined 13-24 share: `2分` only when the evidence is verified.
- Use `3分` only when the evidence supports a non-female-heavy audience and does not trigger the 13-24 gate.
- If gender/age or fake-traffic evidence is insufficient, do not infer `2分`, `3分`, or `风险小`; pause submission or state the unresolved risk before proceeding.

`预计砍价方案@提报人`:

- Keep it extremely short; target 15 Chinese characters when possible.
- Include only the decision, evidence-based price target/ceiling, cooperation format, or one material condition.
- Do not write CPM or a long creator profile.

## Pricing and negotiation

- Price from recent comparable median effective views, audience geography, format, comment quality, sponsor performance, and verified conversion evidence.
- Do not price from followers or one viral post.
- If quote, geography, or effective views are missing, give a provisional stance and list the missing proof.
- Keep content fit and price approval separate. A good creator can still be overpriced.
- Use conservative first-test pricing and a real walk-away ceiling. Add rights or deliverables only when they have value.

## Gmail and communication

- Reconcile requests, commitments and campaign status against the authorized email thread and tracking workbook if available. Check the relevant platform and publication month, and refresh the latest record before stating that an item is complete.
- Distinguish confirmed facts from proposed changes. For replies, route to the creator communication skill and use the recipient's language.
- If the campaign workbook is unavailable, state which status remains unverified.

## Script and published-video review

- Review demand awakening before grammar or polish.
- Position Atoms as an AI business team/business system, not only a website generator.
- Prefer real business loops: leads, bookings, login, database, payment, deployment, SEO, analytics, or revenue.
- Do not claim a function, payment, deployment, or integration is working unless it is demonstrated.
- For post-campaign analysis, separate human visual/delivery judgment from machine transcript/timeline judgment.
