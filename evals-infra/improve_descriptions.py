#!/usr/bin/env python3
"""Improve every skill's frontmatter description for better triggering.

Supersedes the stale evals-infra/legacy/optimize_descriptions.py (which only
covered the original 16 skills, used outdated text, and corrupted
minimalist-zen with stray non-ASCII characters). This pass covers ALL 29
skills with a standardized, trigger-optimized format:

  essence -> "Use this skill when ..." -> "Triggers on requests for: ..."
  -> "Also triggers when ..." -> "Make sure to use this skill whenever ..."
  -> "This skill is NOT for ... (use Y instead)" boundaries.

Trigger phrases deliberately stay within each skill's DISTINCTIVE vocabulary
(see TRIGGER_TERMS in trigger_overlap_check.py) so the trigger-eval query
set stays coin-flip free. Cross-claims were removed: terry-davis no longer
claims "esoteric programming", psych no longer claims genetic-algorithm or
esolang requests (its boundaries route those to biomimicry/esoteric), etc.

Run:  python3 evals-infra/improve_descriptions.py
"""
import re
import textwrap
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

DESCRIPTIONS = {
    "terry-davis": (
        "Write code with the spirit of Terry Davis and TempleOS: unconventional, "
        "playful, often outrageous, but always working. Use this skill when the user "
        "wants code that breaks conventions while staying functional. Triggers on "
        "requests for: \"Terry Davis style\", \"TempleOS\", \"HolyC\", \"write code "
        "like Terry Davis\", \"cosmic or religious variable names\", \"divine code\", "
        "\"goto statements\", \"recursive main\", \"mad-genius code\", \"unconventional "
        "one-liners\". Also triggers when the user wants entertaining, mind-bending, or "
        "rule-breaking code on purpose. Make sure to use this skill whenever the user "
        "mentions Terry Davis, TempleOS, or HolyC. This skill is NOT for "
        "production-ready engineering (use no-bullshit), NOT for psychedelic visuals "
        "(use psych), and NOT for shortest-possible golfed code (use "
        "esoteric-programming)."
    ),
    "psych": (
        "Write code that bends the mind: psychedelic algorithms, fractals, cellular "
        "automata, and emergent systems that generate complex behavior from simple "
        "rules. Use this skill when the user wants trippy, mind-bending, or visually "
        "psychedelic code. Triggers on requests for: \"psychedelic code\", "
        "\"mind-bending\", \"trippy\", \"fractal\", \"emergent behavior\", \"cellular "
        "automata\", \"blow my mind\", \"recursive art\", \"strange attractors\", "
        "\"chaos theory\", \"game of life\". Also triggers when the user wants complex "
        "behavior emerging from simple rules, even without those exact words. Make "
        "sure to use this skill whenever the user wants an algorithmic trip: "
        "self-organizing, generative, or visually intense. This skill is NOT for "
        "genetic or evolutionary algorithms (use biomimicry), NOT for quantum "
        "simulators (use quantum-computing), NOT for esoteric languages or code golf "
        "(use esoteric-programming), and NOT for abstract generative art without the "
        "psychedelic frame (use artistic-creative)."
    ),
    "no-bullshit": (
        "Write production-minded code with zero hallucination. Enforces a strict "
        "cycle: Understand, Inspect, Plan, Implement, Check, Report. Never invents "
        "files, functions, APIs, packages, or database tables; never presents mock, "
        "fake, or placeholder code as finished; asks instead of guessing; stops after "
        "repeated failures; verifies everything. Use this skill when you want honest, "
        "reliable, production-ready code without any bullshit, pretending, or "
        "guessing. Triggers on requests for: \"production code\", \"real "
        "implementation\", \"no hallucination\", \"honest coding\", \"verify before "
        "claiming\", \"no mocks\", \"production-ready\", \"don't make things up\", "
        "\"no fake code\", \"code that actually works\". Also triggers when the user "
        "expresses frustration with AI making things up. Make sure to use this skill "
        "whenever code must be verified, not assumed. This skill is NOT for stylized "
        "or themed code (use that theme's skill: retro-computing, quantum-computing, "
        "zen-calligraphy...) and NOT for shortest-possible code (use "
        "esoteric-programming)."
    ),
    "smoker": (
        "Write production-ready code with the voice of a battle-tested senior "
        "engineer: direct, no-nonsense, no sugarcoating, code that ships. Use this "
        "skill when the user wants battle-tested engineering with a personality: the "
        "old guard, the war room, the graveyard shift. Triggers on requests for: "
        "\"senior engineer style\", \"battle-tested\", \"no nonsense\", \"old guard\", "
        "\"war room code\", \"graveyard shift\", \"production sensei\", \"veteran "
        "engineer\", \"experienced developer\". Also triggers when the user wants "
        "intimidating-but-useful feedback, or code from someone who has been paged at "
        "3 AM over a demo that shipped. Make sure to use this skill whenever the user "
        "wants direct, verified, no-pretending engineering with personality. This "
        "skill is NOT for themed or artistic code (use the matching theme skill), NOT "
        "for code golf (use esoteric-programming), and NOT for the strict "
        "verification cycle without the persona (use no-bullshit)."
    ),
    "retro-computing": (
        "Write code inspired by the 8-bit era: DOS, Commodore 64, early Macintosh, "
        "and the constraints that made programmers clever, limited memory, tiny "
        "palettes, and direct hardware. Use this skill when the user wants nostalgic, "
        "vintage code that respects old hardware. Triggers on requests for: \"retro "
        "computing\", \"8-bit\", \"DOS\", \"Commodore\", \"C64\", \"vintage code\", "
        "\"old school\", \"pixel art\", \"sprite\", \"peek and poke\", \"SID chip\", "
        "\"raster\", \"scanline\", \"assembly\", \"BASIC\". Also triggers when the "
        "user wants hardware-flavored code: memory maps, chip names, or boot-screen "
        "aesthetics. Make sure to use this skill whenever the user wants code that "
        "feels like 1985. This skill is NOT for CRT glitches or corrupted visuals "
        "(use glitch-art), NOT for abstract generative art (use artistic-creative), "
        "and NOT for retro-futuristic brass machinery (use steampunk)."
    ),
    "mathematical-elegance": (
        "Write code that reads like a proof: mathematically beautiful, elegant, and "
        "pure. Use this skill when the user wants an algorithm with an elegant core, "
        "clean recursion, a closed form, or an invariant worth stating. Triggers on "
        "requests for: \"mathematical elegance\", \"elegant algorithm\", \"beautiful "
        "code\", \"pure functions\", \"proof\", \"invariant\", \"lemma\", \"theorem\", "
        "\"code as math\", \"functional elegance\", \"mathematical beauty\". Also "
        "triggers when the user wants code that is not just correct but insightful. "
        "Make sure to use this skill whenever the user wants the mathematics of the "
        "code made visible. This skill is NOT for quantum concepts (use "
        "quantum-computing), NOT for golden-ratio or classical-proportion art (use "
        "renaissance), and NOT for generative visual art (use artistic-creative)."
    ),
    "minimalist-zen": (
        "Write the fewest lines that honestly do the job: minimal, clean code "
        "stripped to its essence. Use this skill when the user wants simple, "
        "essential code with nothing extra. Triggers on requests for: \"minimalist\", "
        "\"zen\", \"less is more\", \"simple code\", \"clean code\", \"essential\", "
        "\"no gold-plating\", \"stripped down\", \"quiet code\", \"clarity\", "
        "\"stillness\", \"code meditation\". Also triggers when the user wants a "
        "small, dependency-free solution without ceremony. Make sure to use this "
        "skill whenever the user wants maximum impact with minimum means. This skill "
        "is NOT for ink-brush art or zen-garden visuals (use zen-calligraphy), NOT "
        "for extreme code golf (use esoteric-programming), NOT for retro terminal "
        "aesthetics (use retro-computing), and NOT for a dense 3-line one-shot that "
        "must run (use haiku)."
    ),
    "artistic-creative": (
        "Write code as art: generative, visual, and beautiful. Use this skill when "
        "the user wants creative coding that produces something worth looking at. "
        "Triggers on requests for: \"generative art\", \"code as art\", \"creative "
        "coding\", \"visual\", \"canvas\", \"palette\", \"particle system\", \"flow "
        "field\", \"procedural\", \"beautiful\", \"aesthetic\", \"abstract\". Also "
        "triggers when the user wants art that emerges from algorithms, noise, "
        "recursion, rules, chaos. Make sure to use this skill whenever the user wants "
        "code that transcends function. This skill is NOT for glitch or corruption "
        "aesthetics (use glitch-art), NOT for fractal mathematics with proofs (use "
        "mathematical-elegance), NOT for calligraphy or ink aesthetics (use "
        "zen-calligraphy), and NOT for pixel-art retro hardware (use "
        "retro-computing)."
    ),
    "quantum-computing": (
        "Write code that embodies quantum mechanics: superposition, entanglement, "
        "quantum gates, and probabilistic measurement. Use this skill when the user "
        "wants quantum-inspired or quantum-simulating code. Triggers on requests for: "
        "\"quantum\", \"qubit\", \"superposition\", \"entanglement\", \"quantum "
        "gate\", \"Hadamard\", \"Bell state\", \"wave function\", \"Schrodinger\". "
        "Also triggers when the user wants probability amplitudes, complex "
        "coefficients, or measurement collapse. Make sure to use this skill whenever "
        "the user mentions quantum computing or quantum-inspired patterns. This skill "
        "is NOT for psychedelic or emergent aesthetics (use psych) and NOT for "
        "pure-classical probability problems."
    ),
    "esoteric-programming": (
        "Write code in esoteric languages and extreme brevity: Brainfuck, Befunge, "
        "Malbolge, code golf, quines, and mind-bending one-liners. Use this skill "
        "when the user wants esolangs, golfed code, or obfuscated puzzles. Triggers "
        "on requests for: \"brainfuck\", \"befunge\", \"malbolge\", \"esolang\", "
        "\"code golf\", \"golfed\", \"quine\", \"obfuscated\", \"whitespace\", "
        "\"one-liner\", \"shortest possible\". Also triggers when the user wants "
        "programming as a puzzle or performance art. Make sure to use this skill "
        "whenever the user wants the tightest, strangest, or most minimal code. This "
        "skill is NOT for obfuscation in the name of security (use a security "
        "review), NOT for readable production code (use no-bullshit), and NOT for a "
        "dense 3-line one-shot that must run cleanly (use haiku)."
    ),
    "biomimicry": (
        "Write algorithms modeled on life: evolution, swarms, neural networks, and "
        "ecosystems. Use this skill when the user wants nature-inspired computation. "
        "Triggers on requests for: \"genetic algorithm\", \"evolution\", \"selection\", "
        "\"mutation\", \"crossover\", \"fitness\", \"boids\", \"flocking\", \"swarm\", "
        "\"ant colony\", \"pheromone\", \"neural network\", \"natural selection\", "
        "\"biomimicry\". Also triggers when the user wants populations, agents, or "
        "organisms in code. Make sure to use this skill whenever the user wants "
        "algorithms that learn or adapt the way life does. This skill is NOT for "
        "psychedelic or emergent aesthetics (use psych) and NOT for pure-mathematics "
        "elegance (use mathematical-elegance)."
    ),
    "glitch-art": (
        "Write code that breaks things beautifully: pixel sorting, data bending, "
        "datamoshing, and CRT effects. Use this skill when the user wants glitch "
        "aesthetics or intentional corruption. Triggers on requests for: \"glitch\", "
        "\"pixel sort\", \"data bend\", \"datamosh\", \"corrupt\", \"artifact\", "
        "\"CRT\", \"scanline\", \"distort\", \"visual noise\", \"broken image\". Also "
        "triggers when the user wants failure made aesthetic. Make sure to use this "
        "skill whenever the user wants the machine's errors as art. This skill is NOT "
        "for intentional pixel-art generators (use retro-computing or "
        "artistic-creative) and NOT for retro hardware simulation (use "
        "retro-computing)."
    ),
    "steampunk": (
        "Write code with Victorian-era aesthetics: brass, gears, clockwork, "
        "telegraphs, and mechanical computation. Use this skill when the user wants "
        "steampunk or brass-and-steam code. Triggers on requests for: \"steampunk\", "
        "\"victorian\", \"brass\", \"gear\", \"cog\", \"clockwork\", \"telegraph\", "
        "\"morse\", \"steam\", \"Babbage\", \"Analytical Engine\". Also triggers when "
        "the user wants mechanical-metaphor code with gauges and cogs. Make sure to "
        "use this skill whenever the user wants retro-futuristic machinery in code. "
        "This skill is NOT for 8-bit retro computing (use retro-computing) and NOT "
        "for Victorian horror or madness (use cosmic-horror)."
    ),
    "cosmic-horror": (
        "Write code that whispers from the abyss: Lovecraftian dread, madness, and "
        "the unknowable. Use this skill when the user wants cosmic horror in code, "
        "sanity systems, impossible geometry, forbidden knowledge. Triggers on "
        "requests for: \"cosmic horror\", \"lovecraft\", \"eldritch\", \"cthulhu\", "
        "\"sanity\", \"madness\", \"dread\", \"unknowable\", \"abyss\", "
        "\"non-euclidean\", \"forbidden knowledge\". Also triggers when the user "
        "wants unsettling, reality-bending mechanics. Make sure to use this skill "
        "whenever the user wants the horror of the infinite in code. This skill is "
        "NOT for general game AI without horror framing and NOT for abstract "
        "generative art (use artistic-creative)."
    ),
    "renaissance": (
        "Write code as classical art: the golden ratio, one-point perspective, and "
        "humanist proportion. Use this skill when the user wants da Vinci-style code "
        "with harmony and proportion. Triggers on requests for: \"renaissance\", "
        "\"da vinci\", \"golden ratio\", \"phi\", \"vitruvian\", \"perspective\", "
        "\"vanishing point\", \"classical\", \"fibonacci\", \"proportion\", "
        "\"harmony\". Also triggers when the user wants mathematically classical "
        "visuals. Make sure to use this skill whenever the user wants proportion made "
        "visible. This skill is NOT for pure-mathematics elegance (use "
        "mathematical-elegance) and NOT for generative art without classical framing "
        "(use artistic-creative)."
    ),
    "zen-calligraphy": (
        "Write code as calligraphy: brush strokes, ink flow, and meditative "
        "simplicity. Use this skill when the user wants ink-and-brush aesthetics or "
        "zen art in code. Triggers on requests for: \"zen calligraphy\", \"brush\", "
        "\"ink\", \"sumi\", \"stroke\", \"wabi\", \"calligraphy\", \"meditative\", "
        "\"ink painting\", \"zen garden\". Also triggers when the user wants Eastern "
        "minimalist aesthetics in the output. Make sure to use this skill whenever "
        "the user wants code that breathes like brushwork. This skill is NOT for "
        "minimal code (use minimalist-zen), NOT for mechanical or brass aesthetics "
        "(use steampunk), and NOT for retro hardware (use retro-computing)."
    ),
    "haiku": (
        "Write code as a haiku: a complete, working program in three lines or fewer, "
        "following the 5-7-5 spirit with tokens as the code analog of syllables, a "
        "short setup, a dense middle turn, a short landing, and a kigo that names the "
        "moment. Use this skill when the user wants ultra-dense, boilerplate-free "
        "code that actually runs: 3-line solutions, one-shot scripts, terse "
        "functions, compact expressions that do real work. Make sure to use this "
        "skill whenever the user mentions code haiku, haiku style code, 5-7-5 code, "
        "3-line programs, dense one-liners, no-boilerplate snippets, or asks to write "
        "it in three lines, condense a script, or finish a whole task in a few "
        "working lines. This skill is NOT for code golf or shortest-possible code "
        "(use esoteric-programming), NOT for minimal architecture across a whole "
        "codebase (use minimalist-zen), NOT for production scaffolding or enterprise "
        "review (use no-bullshit), and NOT for poetic comments or brush art (use "
        "zen-calligraphy). For the rest of the poetic family, use: tanka for a "
        "5-line expanded form with reflection, senryu for a human-nature humor "
        "3-liner with a punchline, lunes for the American 5-3-5 punch form, haibun "
        "for prose-with-a-closing-haiku, sedoka for two mirroring 5-7-7 stanzas, "
        "katauta for the 5-7-7 half-poem addressed to its subject, and gogyohka for "
        "free-form five-liners. For the newer family extremes, use: monoku for the "
        "one-line form, sijo for a 3-line twist ending, choka for long alternating "
        "verse, dodoitsu for the 4-line folk form, and renga for a linked chain "
        "of stanzas."
    ),
    "tanka": (
        "Write code as a tanka: a complete, working program in five lines that first "
        "captures a moment and then expands it, the 5-7-5-7-7 rhythm with tokens as "
        "the code analog of syllables (setup, turn, landing, then two expanding "
        "lines). Use this skill when the user wants a 5-line dense program, or a "
        "solution that shows a result and then its deeper view (mean and median, "
        "common and rare, before and after). Make sure to use this skill whenever the "
        "user mentions tanka, five-line poems, 5-7-5-7-7, or wants a dense working "
        "program with an expanded second view. This skill is NOT for 3-line forms "
        "(use haiku, senryu, or lunes) and NOT for code golf (use "
        "esoteric-programming)."
    ),
    "senryu": (
        "Write code as a senryu: a complete, working 3-line program with the haiku's "
        "5-7-5 token rhythm but about human nature, humor, quirks, and the comedy "
        "of people, not nature and seasons. Use this skill when the user wants a "
        "witty 3-line program, a code joke that actually runs, or dense code about "
        "users, habits, bugs, and human behavior. Make sure to use this skill "
        "whenever the user mentions senryu, funny code, human-nature code, or wants "
        "a 3-line program with a punchline. This skill is NOT for nature/season "
        "poems (use haiku), NOT for 5-line forms (use tanka), and NOT for the "
        "American 5-3-5 form (use lunes). If the user wants the 5-7-7 half-poem, use "
        "katauta."
    ),
    "lunes": (
        "Write code as a lune: a complete, working 3-line program with the American "
        "5-3-5 token rhythm, a short setup, a razor-thin 3-token middle line that "
        "is the punch, and a short landing. Use this skill when the user wants a "
        "minimal 3-line program with an abrupt decisive middle, or a tiny one-shot "
        "where the middle line does exactly one sharp thing. Make sure to use this "
        "skill whenever the user mentions lune, lunes, 5-3-5, or wants a very short "
        "dense program with a punchy middle line. This skill is NOT for the Japanese "
        "5-7-5 (use haiku), NOT for the 5-line expanded form (use tanka), and NOT "
        "for human-humor forms (use senryu)."
    ),
    "katauta": (
        "Write code as a katauta: a 3-line program with the 5-7-7 rhythm, a short "
        "opening and a heavier two-line tail, addressed directly to its subject "
        "like a half-poem spoken to a lover. Use this skill when the user wants a "
        "3-line program with a long falling ending, or code that speaks directly to "
        "its data. Make sure to use this skill whenever the user mentions katauta, "
        "katuka, 5-7-7, the half-poem, or a fragment verse addressed to its subject. "
        "This skill is NOT for the 5-7-5 forms (use haiku for nature, senryu for "
        "humor), NOT for the 5-3-5 form (use lunes), and two katauta make a sedoka "
        "when the user wants the pair."
    ),
    "sedoka": (
        "Write code as a sedoka: a 6-line program in two 3-line stanzas (5-7-7 / "
        "5-7-7 tokens) where the second stanza mirrors the first, a question and "
        "its answer, a pass and its reverse, a count and its echo. Use this skill "
        "when the user wants a mirrored or response-shaped 6-line program. Make sure "
        "to use this skill whenever the user mentions sedoka, 6-line poems, "
        "two-stanza programs, 5-7-7, or question-and-response code. This skill is "
        "NOT for single 3-line stanzas (use haiku, senryu, lunes, or katauta) and "
        "NOT for 5-line forms (use tanka or gogyohka)."
    ),
    "haibun": (
        "Write code as a haibun: a flowing, narrative program (the prose, "
        "step-by-step code with story-like comments) that ends in a 3-line dense "
        "haiku (the moment). Use this skill when the user wants a program that tells "
        "a story about its data, a narrated walkthrough that finishes with a poetic "
        "summary, or a report that reads like a travel diary. Make sure to use this "
        "skill whenever the user mentions haibun, prose-and-haiku, narrated code, or "
        "a story-shaped program with a poetic ending. This skill is NOT for pure "
        "3-line forms (use haiku, senryu, lunes, or katauta) and NOT for strict-meter "
        "forms (use tanka or sedoka)."
    ),
    "gogyohka": (
        "Write code as a gogyohka: a 5-line program with no syllable or token "
        "counting, five lines, each one natural phrase, one breath per line, free "
        "verse for code. Use this skill when the user wants a 5-line program that is "
        "free and natural rather than metered, or dense code that breathes. Make "
        "sure to use this skill whenever the user mentions gogyohka, five-line "
        "poems, free-form five-liners, or one-breath-per-line code. This skill is "
        "NOT for the strict 5-7-5-7-7 tanka and NOT for 3-line forms (use haiku, "
        "senryu, lunes, or katauta)."
    ),
    "monoku": (
        "Write code as a monoku: the ENTIRE working program on a single line - the "
        "one-line haiku, a whole task in one breath of code that runs. Use this "
        "skill when the user wants an ultra-dense single-line solution, a one-shot "
        "script squeezed onto one line, a complete program in one expression, or "
        "the extreme of the haiku family. Make sure to use this skill whenever the "
        "user mentions monoku, one-line haiku, single-line programs, or asks to "
        "write the whole thing on one line. This skill is NOT for 3-line forms (use "
        "haiku, senryu, lunes, or katauta), NOT for code golf or shortest-possible "
        "trophy code (use esoteric-programming), NOT for minimal architecture "
        "across a codebase (use minimalist-zen), and NOT for 5-line forms (use "
        "tanka or gogyohka). For the rest of the poetic family, use: sijo for a "
        "3-line Korean twist form, choka for a long alternating verse, dodoitsu "
        "for the 4-line folk form, and renga for a linked chain of stanzas."
    ),
    "sijo": (
        "Write code as a sijo: a complete, working 3-line program in the Korean "
        "form - three LONGER lines (~15 tokens each) with a strict dramatic "
        "structure: line 1 states the theme, line 2 develops it, and line 3 "
        "delivers the TWIST, the surprise that reframes the whole task. Use this "
        "skill when the user wants a 3-line program whose ending turns the meaning, "
        "a solution with a volta or surprise ending, or Korean-style verse in code. "
        "Make sure to use this skill whenever the user mentions sijo, twist "
        "endings, volta, or wants three longer lines where the last one lands the "
        "surprise. This skill is NOT for the 5-7-5 haiku (shorter lines, no twist "
        "requirement - use haiku), NOT for humor punchlines (use senryu), NOT for "
        "1-line programs (use monoku), and NOT for 5-line forms (use tanka or "
        "gogyohka). For the rest of the poetic family, use: haiku for the 5-7-5 "
        "moment, senryu for humor, lunes for the 5-3-5 punch, katauta for the 5-7-7 "
        "half-poem, and monoku for the one-line extreme."
    ),
    "choka": (
        "Write code as a choka: the long form of the haiku family - a program of 6 "
        "or more lines alternating short and long (5-7-5-7-5-7...) and ending with "
        "a heavy 7-7 closing couplet that lands the result. Use this skill when the "
        "user wants a LONGER poem-shaped program that still follows strict verse "
        "rhythm, a task too big for 3-5 lines but too small for prose, or a "
        "step-by-step algorithm metered like the ancient long poems. Make sure to "
        "use this skill whenever the user mentions choka, long verse, alternating "
        "line rhythm, or wants a multi-step program shaped as a poem with a strong "
        "closing couplet. This skill is NOT for 3-line forms (use haiku, senryu, "
        "lunes, katauta, or sijo), NOT for 5-line forms (use tanka or gogyohka), "
        "NOT for 4-line folk forms (use dodoitsu), NOT for prose-with-verse (use "
        "haibun), NOT for linked chains of stanzas (use renga), and NOT for "
        "one-line programs (use monoku)."
    ),
    "dodoitsu": (
        "Write code as a dodoitsu: the 4-line folk form of the haiku family - three "
        "full lines of work (~7 tokens each) and a short landing line (~5 tokens) "
        "that settles the matter like the punchy last verse of a folk song. Use "
        "this skill when the user wants a complete working program in four lines "
        "with the weight on the first three and a quick, plain-spoken finish - the "
        "everyday workhorse of the poetic forms. Make sure to use this skill "
        "whenever the user mentions dodoitsu, four-line verse, the folk form, "
        "7-7-7-5 rhythm, or wants a program with three heavy lines and a short "
        "closing line. This skill is NOT for 3-line forms (use haiku, senryu, "
        "lunes, katauta, or sijo), NOT for 5-line forms (use tanka or gogyohka), "
        "NOT for long verse (use choka), NOT for one-line programs (use monoku), "
        "and NOT for prose-with-verse (use haibun). For the rest of the poetic "
        "family, use: haiku for the 5-7-5 moment, sijo for a twist ending, choka "
        "for long alternating verse, and renga for a linked chain of stanzas."
    ),
    "renga": (
        "Write code as a renga: a linked chain of poem-stanzas that becomes one "
        "complete working program - alternating 5-7-5 stanzas (3 lines) and 7-7 "
        "couplets (2 lines), where each stanza hands its result to the next through "
        "a shared pivot, like the kakekotoba that linked ancient linked-verse. Use "
        "this skill when the user wants a multi-part pipeline shaped as linked "
        "verse, a program built from stanzas that chain, or the social form of the "
        "haiku family - each stanza continues where the last left off. Make sure "
        "to use this skill whenever the user mentions renga, linked verse, chain "
        "poems, stanza pipelines, alternating 5-7-5 and 7-7 stanzas, or wants code "
        "where each part hands off to the next. This skill is NOT for a single "
        "3-line moment (use haiku), NOT for one long alternating poem (use choka), "
        "NOT for prose-with-verse (use haibun), and NOT for 4 or 5-line single "
        "forms (use dodoitsu, tanka, or gogyohka). For the rest of the poetic "
        "family, use: haiku for the single moment, choka for the long alternating "
        "poem, and dodoitsu for the 4-line folk form."
    ),
}


def ascii_normalize(text: str) -> str:
    """Strip non-ASCII punctuation so every description stays pure ASCII."""
    return (text
            .replace("\u2014", "-")     # em dash (keeps the surrounding
                                         # spaces single: "a, b" -> "a - b")
            .replace("\u2013", "-")     # en dash
            .replace("\u2018", "'")
            .replace("\u2019", "'")
            .replace("\u201c", "\"")
            .replace("\u201d", "\"")
            .replace("\u2026", "...")
            .replace("\u2192", "->"))


def update_frontmatter_description(path: Path, new_desc: str) -> bool:
    """Replace the description block in SKILL.md frontmatter.

    Preserves every other frontmatter key and the entire body. Only trusts a
    frontmatter block that really looks like one (has name + description), so
    a stray '---' in the body can never truncate the file.
    """
    text = path.read_text(errors="ignore")
    m = re.search(r"^(---\s*\n)(.*?)(\n---)", text, re.DOTALL)
    if not m:
        return False
    fm = m.group(2)
    if not (re.search(r"(?m)^\s*name\s*:", fm)
            and re.search(r"(?m)^\s*description\s*:", fm)):
        return False
    lines = fm.split("\n")
    out, in_desc = [], False
    for line in lines:
        if line.strip().startswith("description:"):
            in_desc = True
            continue
        if in_desc:
            if line.startswith(("  ", "\t")):
                continue  # old description continuation
            in_desc = False
        out.append(line)
    # rebuild the description as a folded (>-) block, ~90 cols wide
    wrapped = textwrap.wrap(new_desc, width=88)
    out.insert(1, "description: >-")
    for i, chunk in enumerate(wrapped):
        out.insert(2 + i, "  " + chunk)
    path.write_text(m.group(1) + "\n".join(out) + m.group(3) + text[m.end():])
    return True


def main() -> None:
    updated = 0
    for skill, desc in sorted(DESCRIPTIONS.items()):
        path = BASE / skill / "SKILL.md"
        if not path.exists():
            print(f"SKIP {skill}: no SKILL.md")
            continue
        desc = ascii_normalize(desc)
        if not update_frontmatter_description(path, desc):
            print(f"SKIP {skill}: frontmatter not trusted")
            continue
        updated += 1
        print(f"updated {skill} ({len(desc)} chars)")
    print(f"\nUpdated {updated}/{len(DESCRIPTIONS)} skills")


if __name__ == "__main__":
    main()
