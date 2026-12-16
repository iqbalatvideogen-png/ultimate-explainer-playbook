#!/usr/bin/env python3
"""style_router.py - suggest sibling style skills for each beat of an explainer.

Usage
  style_router.py --list                         list content types
  style_router.py --type process --type scale     suggestions for content types
  style_router.py --tone playful --type process   tone re-ranks candidates
  style_router.py --beats beats.json --anchor kurzgesagt-style
                                                  route every beat, preferring the anchor style
                                                  ([{"id":"B01","type":"process","tone":"serious"}])
  style_router.py --markdown                      print the full decision matrix as markdown

The matrix encodes the decision rules from SKILL.md; it is a starting point, and the
user's chosen series identity always wins.
"""
import argparse
import json
import sys

# content type -> (description, [(skill, base score, tones it suits)])
MATRIX = {
    "abstract-math": ("Equations, proofs, transformations, algorithms", [
        ("3blue1brown-style", 5, "serious calm"),
        ("manim-animation-engine", 4, "serious calm"),
        ("whiteboard-sketch-style", 3, "friendly playful"),
    ]),
    "process": ("How something works step by step (mechanism, pipeline)", [
        ("branch-education-cutaway-style", 5, "serious premium"),
        ("kurzgesagt-style", 4, "playful friendly"),
        ("whiteboard-sketch-style", 4, "friendly calm"),
        ("bytebytego-system-design-style", 3, "serious technical"),
    ]),
    "software-system": ("Architectures, networks, data flow, cloud, agents", [
        ("bytebytego-system-design-style", 5, "technical serious"),
        ("neural-network-explainer-style", 3, "technical"),
        ("whiteboard-sketch-style", 3, "friendly"),
    ]),
    "ai-model": ("Neural networks, attention, embeddings, training", [
        ("neural-network-explainer-style", 5, "technical serious"),
        ("3blue1brown-style", 4, "calm serious"),
        ("bytebytego-system-design-style", 2, "technical"),
    ]),
    "biology-medicine": ("Cells, organs, drugs, disease mechanisms", [
        ("medical-3d-animation-style", 5, "serious premium"),
        ("kurzgesagt-style", 4, "playful friendly"),
        ("whiteboard-sketch-style", 3, "friendly calm"),
    ]),
    "scale": ("Sizes, distances, big numbers, money at scale", [
        ("scale-comparison-3d-style", 5, "awe serious playful"),
        ("kurzgesagt-style", 3, "playful"),
        ("visual-capitalist-data-style", 3, "serious"),
    ]),
    "space": ("Planets, stars, black holes, missions", [
        ("astrum-space-cinematic-style", 5, "awe serious"),
        ("scale-comparison-3d-style", 4, "awe"),
        ("kurzgesagt-style", 3, "playful"),
    ]),
    "data-trend": ("Numbers over time, rankings, comparisons, finance", [
        ("visual-capitalist-data-style", 5, "serious technical"),
        ("vox-style", 3, "serious"),
        ("kinetic-typography-style", 2, "punchy"),
    ]),
    "geography": ("Places, routes, borders, chokepoints, geopolitics", [
        ("johnny-harris-style", 5, "serious awe"),
        ("kings-and-generals-war-map-style", 3, "serious"),
        ("vox-style", 3, "serious"),
    ]),
    "history-war": ("Campaigns, territory changes over time", [
        ("kings-and-generals-war-map-style", 5, "serious"),
        ("oversimplified-style", 4, "playful funny"),
        ("history-3d-reconstruction-style", 3, "awe serious"),
    ]),
    "history-place": ("Ancient or historic places and daily life", [
        ("history-3d-reconstruction-style", 5, "awe calm"),
        ("ted-ed-paper-cutout-style", 3, "calm friendly"),
        ("mythology-storybook-style", 2, "warm"),
    ]),
    "investigation": ("Mysteries, crimes, scandals, evidence", [
        ("lemmino-noir-style", 5, "dark serious"),
        ("fern-style", 4, "serious"),
        ("vox-style", 2, "serious"),
    ]),
    "event-reconstruction": ("What happened where and when (spatial timeline)", [
        ("fern-style", 5, "serious"),
        ("history-3d-reconstruction-style", 3, "awe"),
        ("ai-video-model-prompting", 2, "cinematic"),
    ]),
    "editorial-argument": ("Policy, society, culture, an argued thesis", [
        ("vox-style", 5, "serious"),
        ("stickman-minimal-style", 3, "funny calm"),
        ("visual-capitalist-data-style", 3, "serious"),
    ]),
    "psychology-life": ("Habits, emotions, relationships, everyday choices", [
        ("stickman-minimal-style", 4, "funny calm"),
        ("silent-slice-of-life-style", 4, "warm calm"),
        ("whiteboard-sketch-style", 4, "friendly"),
        ("ted-ed-paper-cutout-style", 3, "warm calm"),
    ]),
    "story-fable": ("Myths, fables, moral stories", [
        ("mythology-storybook-style", 5, "warm awe"),
        ("ted-ed-paper-cutout-style", 4, "warm calm"),
        ("pixel-art-theater-style", 3, "playful"),
        ("ai-video-model-styles", 3, "cinematic playful"),
    ]),
    "comedy-meme": ("Jokes, memes, absurd scenarios", [
        ("stickman-meme-shorts-style", 5, "funny punchy"),
        ("stickman-desktop-action-style", 4, "funny"),
        ("oversimplified-style", 3, "funny"),
    ]),
    "suspense-survival": ("Survival rules, urban legends, eerie stories", [
        ("stickman-survival-thriller-style", 5, "dark"),
        ("retro-crt-tv-style", 4, "dark calm"),
        ("lemmino-noir-style", 3, "dark"),
    ]),
    "curious-facts": ("Short trivia, animal behaviour, odd facts", [
        ("retro-crt-tv-style", 4, "calm playful"),
        ("kurzgesagt-style", 4, "playful"),
        ("kinetic-typography-style", 3, "punchy"),
    ]),
    "host-commentary": ("A recurring presenter's opinion or commentary", [
        ("stickman-talking-host-style", 5, "funny friendly"),
        ("kinetic-typography-style", 3, "punchy"),
    ]),
    "product-launch": ("Your product, app or repo announcement", [
        ("apple-keynote-product-style", 5, "premium"),
        ("kinetic-typography-style", 3, "punchy"),
    ]),
    "machine-hardware": ("Engines, chips, devices, infrastructure", [
        ("branch-education-cutaway-style", 5, "serious premium technical"),
        ("bytebytego-system-design-style", 2, "technical"),
    ]),
    "quote-hook": ("A single statement, list, quiz or countdown for Shorts", [
        ("kinetic-typography-style", 5, "punchy"),
        ("stickman-meme-shorts-style", 3, "funny"),
    ]),
    "terminal-demo": ("Software tutorial with real screen recording", [
        ("deterministic-canvas-engine", 4, "technical"),
        ("bytebytego-system-design-style", 3, "technical"),
        ("kinetic-typography-style", 2, "punchy"),
    ]),
}

TONES = ["serious", "calm", "friendly", "playful", "funny", "punchy", "awe", "dark", "warm",
         "premium", "technical", "cinematic"]


def rank(ctype, tone=None, anchor=None):
    desc, cands = MATRIX[ctype]
    scored = []
    for skill, base, tones in cands:
        bonus = 2 if tone and tone in tones.split() else 0
        if anchor and skill == anchor:
            bonus += 3  # series identity: prefer the anchor style whenever it can carry the beat
        scored.append((base + bonus, skill, tones))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return desc, scored


def print_markdown():
    print("| Content type | What it covers | Primary | Alternatives (tone fit) |")
    print("| --- | --- | --- | --- |")
    for ctype, (desc, cands) in MATRIX.items():
        prim = f"`{cands[0][0]}`"
        alts = "; ".join(f"`{s}` ({t})" for s, _, t in cands[1:])
        print(f"| {ctype} | {desc} | {prim} | {alts} |")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--list", action="store_true", help="list content types")
    p.add_argument("--type", action="append", default=[], help="content type (repeatable)")
    p.add_argument("--tone", choices=TONES, help="desired tone; re-ranks candidates")
    p.add_argument("--beats", help="JSON file: [{id, type, tone?}]")
    p.add_argument("--anchor", help="anchor style skill of the series; preferred when it fits a beat")
    p.add_argument("--markdown", action="store_true", help="print decision matrix as markdown")
    p.add_argument("--json", action="store_true", help="JSON output")
    a = p.parse_args(argv)

    if a.markdown:
        print_markdown(); return 0
    if a.list:
        for k, (d, _) in MATRIX.items():
            print(f"{k:22s} {d}")
        return 0

    jobs = []
    if a.beats:
        with open(a.beats, encoding="utf-8") as fh:
            for b in json.load(fh):
                jobs.append((b.get("id", "?"), b["type"], b.get("tone")))
    for t in a.type:
        jobs.append(("-", t, a.tone))
    if not jobs:
        p.print_help(); return 0

    out, used = [], {}
    for bid, ctype, tone in jobs:
        if ctype not in MATRIX:
            print(f"unknown type '{ctype}'. Use --list.", file=sys.stderr); return 2
        desc, scored = rank(ctype, tone, a.anchor)
        out.append({"beat": bid, "type": ctype, "tone": tone,
                    "primary": scored[0][1], "alternatives": [s for _, s, _ in scored[1:]]})
        used[scored[0][1]] = used.get(scored[0][1], 0) + 1

    if a.json:
        print(json.dumps({"routes": out, "styles_used": used}, indent=2)); return 0
    for r in out:
        alts = ", ".join(r["alternatives"])
        print(f"{r['beat']:5s} {r['type']:20s} -> {r['primary']}   (alt: {alts})")
    if len(used) > 3:
        print(f"\nwarning: {len(used)} different primary styles. Keep a mixed video to 1 anchor style + at most 2 guests;"
              " re-map minor beats to the anchor or unify them with the identity kit.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
