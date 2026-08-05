#!/usr/bin/env python3
"""
Cross-skill trigger-overlap check for the trigger-eval query set.

For every skill's TRUE query set, scans every OTHER skill's trigger terms for
accidental hits, the coin-flip risk where two skills would both fire on the
same prompt. Also verifies each skill's FALSE queries never hit its OWN
trigger terms, and maps which sibling each false query routes to.

  - strong overlap = >= 2 of another skill's terms in a true query (flagged)
  - weak overlap   = exactly 1 term (reported as a note / real boundary case)

Writes trigger_overlap_report.md next to the JSON and exits 1 if any strong
overlap or self-check violation is found.

Usage:  python3 evals-infra/trigger_overlap_check.py
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "evals-infra" / "legacy" / "trigger_eval_queries.json"
REPORT = BASE / "evals-infra" / "legacy" / "trigger_overlap_report.md"

# Curated trigger vocabulary per skill, derived from each description's
# trigger phrases. The skill's own name is included first.
#
# NOTE: these lists are kept aligned with the IMPROVED descriptions in
# improve_descriptions.py / each SKILL.md frontmatter (see sync_descriptions.py).
# Terms that a description explicitly routes to a sibling were pruned here so
# the keyword layer never double-fires where the description would not:
#   - psych: 'neural' -> biomimicry; 'mandelbrot' pruned as well, it is no
#     longer claimed by EITHER psych or mathematical-elegance's new
#     descriptions, so it now routes nowhere
#   - terry-davis: 'obfuscated' -> esoteric-programming
#   - mathematical-elegance: 'euclidean'/'mandelbrot' (not claimed by its new
#     description), 'golden ratio'/'fibonacci' -> renaissance
#   - monoku: 'one breath' pruned (it belongs to gogyohka); 'one-liner'/'dense'
#     pruned (they belong to haiku), monoku keeps only its own shape words
#   - renga: 'stanza' pruned (sedoka claims 'two stanzas'); 'chain' alone is too
#     generic, kept as 'chain poem'
TRIGGER_TERMS = {
    "terry-davis": ["terry davis", "templeos", "holyc", "cosmic", "religious",
                    "goto", "recursive main", "unconventional",
                    "mad genius", "one-liners"],
    "psych": ["psychedelic", "emergent", "fractal", "mind-bending",
              "trippy", "blow my mind", "cellular automata"],
    "no-bullshit": ["no bullshit", "no-bullshit", "placeholder", "real implementation",
                    "actually works", "no hallucination", "production-ready",
                    "don't make things up", "no fake", "no mocks"],
    "smoker": ["old guard", "war room", "graveyard shift", "battle-tested",
               "senior engineer", "no nonsense", "production sensei", "veteran"],
    "retro-computing": ["retro", "8-bit", "dos", "commodore", "c64", "vintage",
                        "pixel art", "sprite", "sid", "basic", "old school", "raster"],
    "mathematical-elegance": ["mathematical", "elegant", "beauty",
                              "proof", "pure", "theorem"],
    "minimalist-zen": ["minimal", "zen", "less is more", "simple", "clean",
                       "essential", "clarity", "stillness"],
    "artistic-creative": ["generative art", "art", "beautiful", "canvas", "palette",
                          "creative coding", "visual", "particle", "aesthetic", "abstract"],
    "quantum-computing": ["quantum", "qubit", "superposition", "entangle",
                          "quantum gate", "hadamard", "bell state", "amplitude"],
    "esoteric-programming": ["brainfuck", "esoteric", "code golf", "golf", "obfuscated",
                             "quine", "malbolge", "befunge", "esolang"],
    "biomimicry": ["genetic algorithm", "evolution", "boids", "flocking", "swarm",
                   "neural network", "natural selection", "ant colony", "biomimicry"],
    "glitch-art": ["glitch", "pixel sort", "data bend", "datamosh", "crt",
                   "scanline", "corrupt", "artifact", "distort"],
    "steampunk": ["steampunk", "victorian", "brass", "gear", "cog", "clockwork",
                  "telegraph", "morse", "steam"],
    "cosmic-horror": ["cosmic horror", "lovecraft", "eldritch", "sanity", "madness",
                      "non-euclidean", "dread", "unknowable", "cthulhu", "abyss"],
    "renaissance": ["renaissance", "da vinci", "golden ratio", "vitruvian",
                    "perspective", "classical", "fibonacci", "vanishing"],
    "zen-calligraphy": ["zen calligraphy", "brush", "ink", "sumi", "stroke",
                        "wabi", "calligraphy", "meditative", "garden"],
    "haiku": ["haiku", "5-7-5", "3-line", "three lines", "one-liner", "dense",
              "no boilerplate"],
    "tanka": ["tanka", "5-7-5-7-7", "five-line", "5-line", "expansion",
              "reflection", "second view", "deeper"],
    "senryu": ["senryu", "funny", "witty", "humor", "punchline", "joke",
               "human-nature"],
    "lunes": ["lune", "lunes", "5-3-5", "razor-thin", "punch"],
    "katauta": ["katauta", "katuka", "5-7-7", "half-poem", "addressed",
                "to you", "fragment"],
    "sedoka": ["sedoka", "6-line", "two stanzas", "two-stanza", "mirror",
               "question", "response", "echo"],
    "haibun": ["haibun", "prose", "narrative", "story", "walkthrough", "poetic"],
    "gogyohka": ["gogyohka", "free-form", "free verse", "one breath",
                 "no meter", "five lines"],
    "monoku": ["monoku", "one-line", "single-line", "single line"],
    "sijo": ["sijo", "twist", "volta", "surprise ending", "korean"],
    "choka": ["choka", "long verse", "alternating", "couplet", "long poem"],
    "dodoitsu": ["dodoitsu", "4-line", "four-line", "folk form",
                 "7-7-7-5", "short landing"],
    "renga": ["renga", "linked verse", "chain poem", "hokku",
              "kakekotoba"],
}


def term_regex(term: str):
    t = re.escape(term.lower())
    if term[0].isalnum():
        t = r"(?<![a-z0-9])" + t
    if term[-1].isalnum():
        t = t + r"(?![a-z0-9])"
    return t


def hits(query: str, terms: list) -> list:
    lower = query.lower()
    return [t for t in terms if re.search(term_regex(t), lower)]


def loose_hits(query: str, terms: list) -> list:
    """Word-prefix matching, used for the false-query ROUTING table only.

    Diagnostic, not the gate: a term matches when it starts a word, so
    stemmed lookalikes still route ("golfed" -> golf, "meditation" ->
    meditat) but a term never matches mid-word ("cognitive" won't hit
    cog, "part" won't hit art). Strong/weak overlap and self-check keep
    using hits() above with strict word boundaries.
    """
    lower = query.lower()
    return [t for t in terms if re.search(r"(?<![a-z0-9])" + re.escape(t), lower)]


def main() -> None:
    data = json.loads(DATA.read_text())
    skills = data["skills"]
    lines = ["# Cross-Skill Trigger-Overlap Report", "",
             f"- Skills: {len(skills)} | Queries: "
             f"{sum(len(s['eval_queries']) for s in skills.values())}", ""]

    strong, weak, self_bad, routing, unrouted = [], [], [], {}, {}
    for skill_a, spec in sorted(skills.items()):
        own_terms = TRIGGER_TERMS.get(skill_a, [])
        for q in spec["eval_queries"]:
            query = q["query"]
            if q["should_trigger"]:
                for skill_b, terms_b in sorted(TRIGGER_TERMS.items()):
                    if skill_b == skill_a:
                        continue
                    got = hits(query, terms_b)
                    if len(got) >= 2:
                        strong.append((skill_a, query, skill_b, got))
                    elif len(got) == 1:
                        weak.append((skill_a, query, skill_b, got))
            else:
                # self-check: a false query must never hit its own skill's terms
                own_hits = hits(query, own_terms)
                if own_hits:
                    self_bad.append((skill_a, query, own_hits))
                # routing: which sibling does this false query actually point at?
                # Loose (substring) match so stemmed lookalikes still route;
                # the gate's overlap checks above keep strict word boundaries.
                best = max(
                    ((b, len(loose_hits(query, t))) for b, t in TRIGGER_TERMS.items()
                     if b != skill_a),
                    key=lambda x: x[1], default=(None, 0))
                if best[1] > 0:
                    routing.setdefault(skill_a, []).append((query, best[0], best[1]))
                else:
                    unrouted.setdefault(skill_a, []).append(query)

    lines.append(f"## Strong overlaps (true query hits >=2 of another skill's terms), "
                 f"{len(strong)}")
    lines.append("")
    for a, q, b, got in strong:
        lines.append(f"- `{a}`: \"{q}\" -> also triggers `{b}` via {got}")
    if not strong:
        lines.append("- none")
    lines.append("")

    lines.append(f"## Weak overlaps (1 term, boundary cases worth knowing), {len(weak)}")
    lines.append("")
    seen = {}
    for a, q, b, got in weak:
        seen.setdefault((a, b), []).append((q, got))
    for (a, b), items in sorted(seen.items()):
        lines.append(f"- `{a}` x `{b}`:")
        for q, got in items[:3]:
            lines.append(f"    - \"{q[:70]}\" via {got}")
    lines.append("")

    lines.append(f"## Self-check violations (false query hits its own terms), "
                 f"{len(self_bad)}")
    lines.append("")
    for a, q, got in self_bad:
        lines.append(f"- `{a}`: \"{q}\" hits {got}")
    if not self_bad:
        lines.append("- none, every false query stays clear of its own skill")
    lines.append("")

    lines.append("## False-query routing (what each false query points at)")
    lines.append("")
    false_count = {a: sum(1 for q in s["eval_queries"] if not q["should_trigger"])
                   for a, s in skills.items()}
    for a in sorted(skills):
        rows = routing.get(a, [])
        targets = {}
        for _, b, n in rows:
            targets[b] = targets.get(b, 0) + 1
        u = unrouted.get(a, [])
        n_false = false_count[a]
        lines.append(f"- `{a}` -> {dict(sorted(targets.items(), key=lambda x: -x[1]))} "
                     f"({len(rows)}/{n_false} routed)")
        for q in u:
            lines.append(f"    - unrouted: {q!r}")
    lines.append("")
    n_routed_all = sum(len(v) for v in routing.values())
    n_unrouted_all = sum(len(v) for v in unrouted.values())
    total_false = sum(false_count.values())
    lines.append(f"- Completeness: {n_routed_all + n_unrouted_all}/{total_false} false "
                 f"queries accounted for ({n_routed_all} routed to a real sibling, "
                 f"{n_unrouted_all} unrouted clean negatives). "
                 "Routed targets always come from the sibling skill list; "
                 "routing uses looser (word-prefix) matching than the gate's "
                 "strict word-boundary overlap checks, so the two sections "
                 "may disagree on an edge query.")
    lines.append("")

    REPORT.write_text("\n".join(lines))

    print(f"Skills: {len(skills)} | Queries: "
          f"{sum(len(s['eval_queries']) for s in skills.values())}")
    print(f"Strong cross-skill overlaps: {len(strong)}")
    for a, q, b, got in strong:
        print(f"  - {a}: \"{q[:60]}\" -> {b} via {got}")
    print(f"Weak overlaps (1 term): {len(weak)}")
    print(f"Self-check violations: {len(self_bad)}")
    for a, q, got in self_bad:
        print(f"  - {a}: \"{q[:60]}\" hits {got}")
    print(f"False-query routing: {n_routed_all} routed, {n_unrouted_all} unrouted "
          f"(of {total_false})")
    print(f"Report: {REPORT.relative_to(BASE)}")
    if strong or self_bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
