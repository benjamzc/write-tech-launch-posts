---
name: write-tech-launch-posts
description: Draft, rewrite, critique, and score high-quality technology product launch posts for X/Twitter using evidence-informed patterns from audited first-party launches. Use for founder or company launch announcements, feature releases, APIs, SDKs, developer tools, AI products, open-source releases, launch-day variants, threads/openers, media recommendations, and improving an existing launch draft without fabricating claims or imitating source posts.
---

# Write Tech Launch Posts

Create clear, credible launch posts that make the product change easy to understand. Optimize for comprehension and specificity before engagement.

## Workflow

### 1. Establish product truth

Collect or infer only what the user has actually provided:

- Product and category
- Target user
- Newly available change
- Existing problem or workflow
- Product mechanism
- Concrete capabilities
- Proof: benchmark, customer, usage, test, or measured outcome
- Availability and CTA
- Author voice: founder, product account, or established brand
- Available media: demo, screenshot, diagram, video, or none

Ask for a missing fact only when drafting without it would require fabrication. Otherwise draft with an explicit placeholder such as `[benchmark]` or omit the unsupported claim.

Never invent metrics, customers, availability, comparisons, or endorsements.

### 2. Choose a launch pattern

Read [references/pattern-library.md](references/pattern-library.md). Select the pattern that best matches the strongest real material:

- Problem → mechanism
- Direct announcement
- Input → output demo
- Worldview → category
- Technical release
- Founder story
- Concise brand launch

Do not force every product into the same formula.

### 3. Draft genuinely different variants

When the user does not specify a count, produce three variants:

1. **Clearest:** prioritize immediate comprehension.
2. **Most compelling:** use the strongest honest tension, proof, or transformation.
3. **Most concise:** preserve the product, mechanism, and CTA with fewer words.

Change the framing and information order, not just synonyms.

Apply these defaults:

- Make the opening two lines understandable without clicking.
- Name the product or category early.
- Explain what changes in the user's workflow.
- Prefer concrete input/output or mechanism language over adjectives.
- Use short paragraphs and deliberate line breaks.
- Include proof only when supplied.
- Use a direct CTA appropriate to availability.
- Avoid hashtags by default; use at most one when strategically necessary.
- Avoid emojis unless they fit the user's established voice.
- Keep threads exceptional; first attempt a strong standalone post.

### 4. Recommend media

Recommend one asset and explain what it must prove:

- **Demo video:** show input, product action, and output quickly.
- **Screenshot:** show a concrete result or workflow state, not a generic dashboard.
- **Diagram:** explain a technical mechanism that text alone cannot clarify.
- **Before/after:** make workflow compression visible.
- **No media:** use when the announcement is already self-contained and media adds no evidence.

Do not assume media makes weak copy strong.

### 5. Critique and score

Read [references/scoring-rubric.md](references/scoring-rubric.md). Evaluate:

- Hook and immediate comprehension
- Product/category clarity
- User outcome
- Mechanism
- Specificity and proof
- Scanability
- Voice and restraint
- CTA

Use the deterministic scorer as a second opinion, not as ground truth:

```bash
python3 "$SKILL_DIR/scripts/score_launch_draft.py" --text "Today we're launching..."
```

`$SKILL_DIR` is this skill's directory. The script also accepts a file or stdin, and `--json` for structured output:

```bash
python3 "$SKILL_DIR/scripts/score_launch_draft.py" --json --file /path/to/draft.txt
```

Rough calibration: strong launch copy scores 80+, workable but generic copy lands near 55–70, and vague teasers fall below 30. The script cannot verify truth, product differentiation, media quality, or audience fit. Apply judgment after it runs.

### 6. Deliver

For a drafting request, return:

1. Selected launch pattern and one-line rationale
2. Distinct post variants
3. Recommended media
4. Claims/placeholders that require verification
5. Optional strongest-version recommendation

For a critique request, return:

1. What works
2. What is unclear or unsupported
3. Rubric score
4. Revised post
5. One alternative framing

## Guardrails

- Treat virality as an outcome influenced by distribution, timing, account reputation, product quality, and media—not a writing guarantee.
- Never copy the wording or distinctive structure of a known post.
- Derive abstract principles rather than reproducing examples.
- Keep third-party explainer patterns separate from first-party launch writing.
- Treat suspicious or unavailable metrics as qualitative evidence only.
- Prefer accurate, natural language over hype, engagement bait, or manufactured urgency.

## References

- Read [references/pattern-library.md](references/pattern-library.md) to select a structure.
- Read [references/scoring-rubric.md](references/scoring-rubric.md) to critique or rank drafts.
- Read [references/anti-patterns.md](references/anti-patterns.md) when a draft feels generic, promotional, or untrustworthy.
- Read [references/evidence-summary.md](references/evidence-summary.md) when explaining why the guidance is evidence-informed or discussing limitations.
