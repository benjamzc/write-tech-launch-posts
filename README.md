# write-tech-launch-posts

A [Codex](https://developers.openai.com/codex) skill for drafting, rewriting, critiquing, and scoring technology product launch posts for X/Twitter.

Guidance is derived from a research pass over public tech launch posts collected via the X API: 309 posts, 102 manually audited, with separate handling for third-party explainers and posts with anomalous metrics.

## Install

```bash
git clone https://github.com/benjamzc/write-tech-launch-posts.git \
  ~/.codex/skills/write-tech-launch-posts
```

## Use

```
Use $write-tech-launch-posts to draft three launch posts for [product]
```

Also handles critique, rewrites, and media recommendations.

## Contents

| Path | Purpose |
|---|---|
| `SKILL.md` | Core workflow |
| `references/pattern-library.md` | 7 launch patterns |
| `references/scoring-rubric.md` | 100-point rubric |
| `references/anti-patterns.md` | Failure modes and fixes |
| `references/evidence-summary.md` | Research basis and limitations |
| `scripts/score_launch_draft.py` | Deterministic heuristic scorer |

## Scorer

```bash
python3 scripts/score_launch_draft.py --text "Today we're launching..."
python3 scripts/score_launch_draft.py --json --file draft.txt
```

Calibration: strong launch copy 80+, generic copy 55–70, vague teasers below 30.

The scorer reads text-visible qualities only. It cannot verify truth, differentiation, media quality, or audience fit.

## Limitations

Evidence-informed, not a guarantee of virality. Reach depends on distribution, timing, account reputation, media, and product newsworthiness. The corpus is modest and drawn from a short time window; public engagement does not reveal paid distribution or algorithmic promotion. Findings are associations, not causal proof.
