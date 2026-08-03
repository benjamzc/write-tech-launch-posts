#!/usr/bin/env python3
"""Heuristically score the text-visible qualities of a tech launch post."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


LAUNCH = re.compile(
    r"\b(?:launch(?:ed|ing)?|introducing|released|shipped|now live|"
    r"now available|is live|are live|out now|available (?:now|today)|"
    r"public beta|early access|generally available|open[- ]sourced?|"
    r"we (?:built|made)|just built)\b",
    re.I,
)
TECH = re.compile(
    r"\b(?:ai|api|sdk|cli|mcp|developer|software|saas|app|platform|tool|"
    r"agent|model|cloud|database|security|design|automation|infrastructure|"
    r"workflow|integration|browser|repository|framework|plugin|extension|"
    r"library|dashboard|editor|runtime|server|endpoint|open source)\b",
    re.I,
)
OUTCOME = re.compile(
    r"\b(?:lets? you|enables? you|allows? you|gives? (?:you|each|every)|"
    r"so you can|so that|can now|without|instead of|"
    r"no longer (?:have|need)|stop(?:s)? having to|"
    r"turns? [\w\s'-]{1,40} into|get(?:s)? back|goes? from [\w\s'-]{1,30} to|"
    r"faster|easier|simpler|automatically|in seconds|one (?:command|call|click))\b",
    re.I,
)
MECHANISM = re.compile(
    r"\b(?:lets?|enables?|allows?|gives?|turns?|connects?|routes?|scans?|builds?|"
    r"generates?|deploys?|runs?|uses?|exchanges?|enforces?|records?|sends?|"
    r"converts?|transforms?|creates?|returns?|stores?|checks?|blocks?|works by|"
    r"powered by|through|one command|one skill|give it|drop a|upload|install|"
    r"integrates?)\b",
    re.I,
)
PROOF = re.compile(
    r"(?:\b(?:benchmarks?|evaluations?|case stud(?:y|ies)|measured|verified|"
    r"tested (?:on|with|against)|used by|trusted by|deployed (?:at|across)|"
    r"in production (?:at|with)|agreement with)\b"
    r"|\b\d[\d,.]*\s*(?:%|x\b|ms\b|users?\b|customers?\b|teams?\b|companies\b|"
    r"transactions?\b|requests?\b|repos(?:itories)?\b|stars?\b|"
    r"seconds?\b|minutes?\b|hours?\b|developers?\b)"
    r"|\b\d[\d,.]*\+)",
    re.I,
)
CTA = re.compile(
    r"\b(?:try it|try now|get started|sign up|join the waitlist|learn more|"
    r"check it out|available now|download|install|read more|start building|"
    r"docs|github|open source)\b|https?://|t\.co/",
    re.I,
)
PROBLEM = re.compile(
    r"\b(?:problem|bottleneck|pain|manual|tired|broke|failure|unreliable|"
    r"complex|fragmented|barrier|slow|expensive|difficult|can't|cannot|"
    r"shouldn't)\b",
    re.I,
)
HYPE = re.compile(
    r"\b(?:revolutionary|game[- ]changing|world[- ]changing|insane|"
    r"unprecedented|ultimate|best ever|massive breakthrough|changes everything)\b",
    re.I,
)
TEASER = re.compile(
    r"\b(?:something big|coming soon|are you ready|stay tuned|you won't "
    r"believe|huge announcement)\b",
    re.I,
)
AUDIENCE = re.compile(
    r"\b(?:agents?|developers?|founders?|teams?|designers?|engineers?|marketers?|"
    r"creators?|companies|startups?|security teams?|product teams?|users?|"
    r"bookkeepers?|accountants?|analysts?|writers?|researchers?|operators?|"
    r"admins?|customers?|for [a-z]+(?:ers|ors|ists)\b)",
    re.I,
)


def clamp(value: int, low: int, high: int) -> int:
    return max(low, min(high, value))


def load_text(args: argparse.Namespace) -> str:
    if args.text is not None:
        return args.text.strip()
    if args.file is not None:
        return Path(args.file).read_text(encoding="utf-8").strip()
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    raise SystemExit("Provide --text, --file, or pipe draft text on stdin.")


def score(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    first_two = " ".join(lines[:2])[:300]
    words = re.findall(r"\b[\w'-]+\b", text)
    hashtags = re.findall(r"(?<!\w)#[A-Za-z0-9_]+", text)
    signal_text = re.sub(r"(?<!\w)#[A-Za-z0-9_]+", "", text)
    signal_lines = [line.strip() for line in signal_text.splitlines() if line.strip()]
    signal_first_two = " ".join(signal_lines[:2])[:300]
    emojis = re.findall(r"[\U0001F300-\U0001FAFF]", text)
    bullets = re.findall(r"(?m)^\s*(?:[-*•→]|\d+[.)])\s+", text)

    has_launch = bool(LAUNCH.search(signal_first_two))
    has_tech = bool(TECH.search(signal_first_two))
    has_outcome = bool(OUTCOME.search(signal_text))
    has_mechanism = bool(MECHANISM.search(signal_text))
    has_proof = bool(PROOF.search(signal_text))
    has_cta = bool(CTA.search(signal_text))
    has_problem = bool(PROBLEM.search(signal_first_two))
    has_audience = bool(AUDIENCE.search(signal_text))
    hype_count = len(HYPE.findall(signal_text))
    teaser_only = bool(TEASER.search(signal_first_two)) and not has_tech

    immediate = 4
    immediate += 6 if has_launch else 0
    immediate += 3 if (has_tech or has_problem or has_outcome) else 0
    immediate += 2 if len(first_two) <= 240 else 0
    immediate -= 7 if teaser_only else 0
    immediate = clamp(immediate, 0, 15)

    clarity = 3
    clarity += 7 if has_tech else 0
    clarity += 3 if has_audience else 0
    clarity += 2 if has_launch else 0
    clarity = clamp(clarity, 0, 15)

    outcome = 3
    outcome += 8 if has_outcome else 0
    outcome += 3 if has_problem else 0
    outcome += 1 if has_audience else 0
    outcome = clamp(outcome, 0, 15)

    mechanism = 3
    mechanism += 10 if has_mechanism else 0
    mechanism += 4 if (bullets or "→" in text or ">" in text) else 0
    mechanism += 3 if has_outcome else 0
    mechanism = clamp(mechanism, 0, 20)

    specificity = 3
    specificity += 7 if has_proof else 0
    specificity += 3 if re.search(r"`[^`]+`|\b(?:npm|pip|github|api|sdk|cli)\b", text, re.I) else 0
    specificity += 2 if bullets else 0
    specificity = clamp(specificity, 0, 15)

    scanability = 3
    if 2 <= len(lines) <= 10:
        scanability += 4
    if bullets or "→" in text:
        scanability += 2
    if 30 <= len(words) <= 180:
        scanability += 1
    if len(lines) == 1 and len(words) > 75:
        scanability -= 3
    scanability = clamp(scanability, 0, 10)

    voice = 5
    voice -= min(3, hype_count)
    voice -= 1 if len(emojis) > 3 else 0
    voice -= 1 if len(hashtags) > 2 else 0
    voice = clamp(voice, 0, 5)

    cta = 5 if has_cta else 1

    deductions = []
    deduction_total = 0
    if not has_tech:
        deductions.append({"reason": "Product/category is not identifiable", "points": 10})
        deduction_total += 10
    if not has_launch:
        deductions.append({"reason": "Launch status is unclear in the opening", "points": 5})
        deduction_total += 5
    if len(hashtags) > 2:
        deductions.append({"reason": "More than two hashtags", "points": 5})
        deduction_total += 5
    if teaser_only:
        deductions.append({"reason": "Teaser withholds the product", "points": 5})
        deduction_total += 5
    if hype_count >= 2:
        deductions.append({"reason": "Excessive superlatives", "points": 5})
        deduction_total += 5

    sections = {
        "immediate_comprehension": immediate,
        "product_and_audience_clarity": clarity,
        "user_outcome": outcome,
        "mechanism": mechanism,
        "specificity_and_proof": specificity,
        "scanability": scanability,
        "voice_and_restraint": voice,
        "cta_and_availability": cta,
    }
    raw = sum(sections.values())
    total = clamp(raw - deduction_total, 0, 100)

    suggestions = []
    if immediate < 11:
        suggestions.append("State what launched and why it matters in the first two lines.")
    if clarity < 11:
        suggestions.append("Name the product category and intended user.")
    if outcome < 11:
        suggestions.append("Describe the user's changed workflow or concrete outcome.")
    if mechanism < 14:
        suggestions.append("Explain how the product creates the outcome using concrete actions or input/output.")
    if specificity < 10:
        suggestions.append("Add a supplied example, implementation detail, benchmark, compatibility note, or proof point.")
    if scanability < 7:
        suggestions.append("Use shorter paragraphs or a compact list to reveal hierarchy.")
    if voice < 4:
        suggestions.append("Remove hype, excessive emoji, or hashtags.")
    if cta < 4:
        suggestions.append("State availability and give the reader a clear next step.")

    return {
        "score": total,
        "raw_score": raw,
        "sections": sections,
        "deductions": deductions,
        "signals": {
            "launch_cue": has_launch,
            "technical_category": has_tech,
            "audience": has_audience,
            "outcome": has_outcome,
            "mechanism": has_mechanism,
            "proof": has_proof,
            "problem_hook": has_problem,
            "cta": has_cta,
            "line_count": len(lines),
            "word_count": len(words),
            "hashtag_count": len(hashtags),
            "emoji_count": len(emojis),
        },
        "suggestions": suggestions,
        "warning": "Text heuristic only: verify every claim and assess product truth, differentiation, audience fit, and media separately.",
    }


def render(result: dict) -> str:
    lines = [f"Score: {result['score']}/100", ""]
    for name, value in result["sections"].items():
        label = name.replace("_", " ").title()
        lines.append(f"- {label}: {value}")
    if result["deductions"]:
        lines.extend(["", "Deductions:"])
        for deduction in result["deductions"]:
            lines.append(f"- -{deduction['points']}: {deduction['reason']}")
    if result["suggestions"]:
        lines.extend(["", "Suggestions:"])
        for suggestion in result["suggestions"]:
            lines.append(f"- {suggestion}")
    lines.extend(["", result["warning"]])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--text", help="Draft text to score.")
    source.add_argument("--file", help="UTF-8 text file containing a draft.")
    parser.add_argument("--json", action="store_true", help="Emit JSON.")
    args = parser.parse_args()

    text = load_text(args)
    if not text:
        raise SystemExit("Draft text is empty.")
    result = score(text)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(render(result))


if __name__ == "__main__":
    main()
