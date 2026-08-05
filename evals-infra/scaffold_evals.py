#!/usr/bin/env python3
"""
Scaffold eval workspaces for the themed + poetic skills.

Iteration-1 uses the SKILLS prompt set (12 themed + 13 poetic forms),
iteration-2 uses the harder EVALS_V2 set, and iteration-3 uses EVALS_V3:
constraint-neutral prompts for the 16 priority skills (smoker,
no-bullshit, terry-davis + all 13 poetic forms) that hide the form's line
budget from the baseline so the skill's compression value is isolated.

Each eval gets an eval_metadata.json containing objective assertions so
the grading step is scriptable and reusable across iterations.
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent  # .../skills

# skill -> (evals, theme keywords for assertions)
SKILLS = {
    "retro-computing": {
        # Design note (leak fix): prompts are THEME-NEUTRAL, they describe
        # the task (a grid animation, a square-wave music player) without
        # naming the theme, so a no-skill baseline cannot learn the theme
        # vocabulary from the prompt. Keywords are THEME-DISTINCTIVE only:
        # generic words a competent baseline uses naturally for these tasks
        # (memory, pixel, chip) were dropped, leaving vocabulary only a
        # retro/8-bit-styled solution would produce.
        "evals": [
            {"id": 1, "name": "sprite-animation",
             "prompt": "Write a C program that animates a small 8x8 monochrome image across a 40-column character grid. The image is stored as bit masks; each frame shifts it one column and redraws the grid to stdout, looping at roughly 60 frames per second.",
             "expected": "C code animating an 8x8 bit-mask image across a 40-column grid with a ~60 fps loop"},
            {"id": 3, "name": "sid-music-player",
             "prompt": "Write a Python program that generates music from three square-wave voices plus one noise voice, sequenced from a compact note table, and renders the result to a WAV file.",
             "expected": "Code synthesizing three square-wave voices + noise from a note table into a WAV file"},
        ],
        "keywords": ["sprite", "8-bit", "sid", "peek", "poke", "raster",
                     "scanline", "c64", "commodore", "palette"],
    },
    "mathematical-elegance": {
        "evals": [
            {"id": 1, "name": "euclidean-gcd",
             "prompt": "Write an elegant implementation of the Euclidean algorithm for GCD",
             "expected": "Mathematically beautiful code with proof of correctness in comments"},
            {"id": 3, "name": "mandelbrot-visualization",
             "prompt": "Write a beautiful visualization of the Mandelbrot set with mathematical commentary",
             "expected": "Code that generates mathematical beauty with explanations of the mathematics"},
        ],
        "keywords": ["proof", "elegant", "theorem", "mathematical", "invariant",
                     "lemma", "elegance", "beauty", "pure", "functional"],
    },
    "minimalist-zen": {
        "evals": [
            {"id": 1, "name": "minimal-hello",
             "prompt": "Write the most minimal possible hello world program in Python",
             "expected": "Extremely simple code with minimal variables and clear structure"},
            {"id": 2, "name": "zen-fibonacci",
             "prompt": "Create a minimalist Fibonacci function with zen-like clarity",
             "expected": "Clean, simple code with minimal abstraction and clear logic"},
        ],
        "keywords": ["zen", "minimal", "simple", "breath", "empty", "stillness",
                     "meditat", "less is more", "clarity", "quiet"],
    },
    "artistic-creative": {
        "evals": [
            {"id": 1, "name": "generative-art",
             "prompt": "Create generative art that produces beautiful abstract patterns",
             "expected": "Code that generates visually stunning abstract art through algorithms"},
            {"id": 2, "name": "particle-system",
             "prompt": "Write a particle system that simulates natural phenomena beautifully",
             "expected": "Visual simulation with aesthetic particle behavior and beautiful rendering"},
        ],
        "keywords": ["generative", "art", "beautiful", "canvas", "palette",
                     "render", "aesthetic", "abstract", "color", "visual"],
    },
    "quantum-computing": {
        # Design note (leak fix): prompts are THEME-NEUTRAL, they describe
        # the physics (a two-state system with complex coefficients and
        # unitary operations) without naming the theme, so a no-skill
        # baseline cannot learn the theme vocabulary from the prompt.
        # Keywords are THEME-DISTINCTIVE only: generic words a neutral
        # simulator baseline uses naturally (amplitude, measure, probability)
        # were dropped, leaving vocabulary only a quantum-styled solution
        # would produce.
        "evals": [
            {"id": 1, "name": "quantum-simulator",
             "prompt": "Write a Python simulator of a two-state system. Each state has two complex coefficients; the system supports applying any 2x2 unitary operation to the coefficients, and observing the system collapses it to one of the two states with likelihood proportional to the squared magnitudes. Print the outcome of a short sequence of operations.",
             "expected": "Simulator of a two-state system with complex coefficients, unitary operations, and probabilistic collapse"},
            {"id": 2, "name": "bell-states",
             "prompt": "Create a Python program that prepares a pair of two-state systems in a shared state whose outcomes are perfectly correlated, then demonstrates the correlation over many trials by printing the joint outcome counts.",
             "expected": "Two correlated two-state systems whose outcomes match across trials"},
        ],
        "keywords": ["qubit", "superposition", "entangle", "hadamard",
                     "quantum", "wave function", "gate"],
    },
    "esoteric-programming": {
        "evals": [
            {"id": 1, "name": "brainfuck-interpreter",
             "prompt": "Write a Brainfuck interpreter in Python",
             "expected": "Complete Brainfuck interpreter with tape and pointer"},
            {"id": 3, "name": "code-golf-reverse",
             "prompt": "Write a code golf solution to reverse a string",
             "expected": "Extremely short programs that reverse strings"},
        ],
        "keywords": ["brainfuck", "befunge", "malbolge", "golf", "quine",
                     "obfusc", "esolang", "whitespace", "tape", "lolcode"],
    },
    "biomimicry": {
        "evals": [
            {"id": 1, "name": "genetic-algorithm",
             "prompt": "Write a genetic algorithm to optimize a function",
             "expected": "Evolutionary algorithm with selection, crossover, and mutation"},
            {"id": 2, "name": "boids-flocking",
             "prompt": "Create a flocking simulation (boids algorithm)",
             "expected": "Swarm intelligence with separation, alignment, and cohesion"},
        ],
        "keywords": ["evolution", "selection", "mutation", "crossover", "swarm",
                     "flock", "pheromone", "organism", "natural", "fitness", "boids"],
    },
    "glitch-art": {
        "evals": [
            {"id": 1, "name": "pixel-sorting",
             "prompt": "Write a pixel sorting algorithm for images",
             "expected": "Code that sorts pixels by brightness creating glitch effects"},
            {"id": 3, "name": "crt-scanline",
             "prompt": "Write a CRT scanline effect generator",
             "expected": "Retro CRT monitor visual effects"},
        ],
        "keywords": ["glitch", "pixel", "sort", "corrupt", "artifact", "scanline",
                     "datamosh", "noise", "crt", "distort"],
    },
    "steampunk": {
        "evals": [
            {"id": 1, "name": "gear-simulator",
             "prompt": "Write a gear mechanism simulator with ASCII art",
             "expected": "Interconnected gears with rotation and visual display"},
            {"id": 5, "name": "telegraph-encoder",
             "prompt": "Write a Victorian telegraph message encoder",
             "expected": "Morse code style encoding with brass aesthetics"},
        ],
        "keywords": ["gear", "brass", "steam", "victorian", "babbage", "clockwork",
                     "analytical", "copper", "morse", "telegraph", "cog"],
    },
    "cosmic-horror": {
        "evals": [
            {"id": 1, "name": "sanity-system",
             "prompt": "Write a sanity system for a horror game",
             "expected": "Sanity mechanics with trauma effects and madness"},
            {"id": 2, "name": "non-euclidean",
             "prompt": "Create a non-Euclidean geometry simulator",
             "expected": "Impossible spaces and non-Euclidean calculations"},
        ],
        "keywords": ["sanity", "madness", "eldritch", "cosmic", "abyss", "unknowable",
                     "horror", "dread", "ancient", "lovecraft"],
    },
    "renaissance": {
        "evals": [
            {"id": 1, "name": "golden-ratio",
             "prompt": "Write a golden ratio visualization generator",
             "expected": "Fibonacci spirals and golden rectangle visualizations"},
            {"id": 2, "name": "perspective-engine",
             "prompt": "Create a perspective drawing engine",
             "expected": "3D to 2D projection with vanishing points"},
        ],
        "keywords": ["golden", "ratio", "proportion", "perspective", "vitruvian",
                     "da vinci", "classical", "harmony", "fibonacci", "vanishing"],
    },
    "haiku": {
        "evals": [
            {"id": 1, "name": "fizzbuzz",
             "prompt": "Write a Python haiku (at most 3 lines of code) that prints FizzBuzz for 1 to 100, and it must actually run",
             "expected": "3 dense lines: import, lambda definition, print/write, produces correct FizzBuzz output"},
            {"id": 2, "name": "word-frequency",
             "prompt": "Write a Python haiku that reads stdin text and prints the 5 most common words with counts",
             "expected": "3 lines using re + Counter, correct output when piped text"},
            {"id": 3, "name": "js-sum",
             "prompt": "Write a JavaScript haiku (at most 3 lines) that sums an array of numbers and logs the total",
             "expected": "3 dense JS lines that work when run with node"},
            {"id": 4, "name": "prime-factors",
             "prompt": "Write a Python haiku that prints the prime factors of a number given on stdin",
             "expected": "3 lines with a recursive lambda that runs and gives correct factors"},
            {"id": 5, "name": "http-server",
             "prompt": "Write a 3-line Python HTTP server that returns 'haiku' on GET requests",
             "expected": "3 lines using http.server, starts and serves without a framework"},
        ],
        "keywords": ["haiku", "5-7-5", "token", "kigo", "dense", "turn", "moment", "three lines"],
    },
    "tanka": {
        "evals": [
            {"id": 1, "name": "mean-median",
             "prompt": "Write a Python tanka (5 lines of code) that reads numbers from stdin and prints both the mean and the median",
             "expected": "5 lines: setup, compute mean, then expand with median, runs and prints both"},
            {"id": 2, "name": "common-rare",
             "prompt": "Write a Python tanka that counts words in stdin and prints the most common AND the rarest words (the reflection)",
             "expected": "5 lines: count words, then expand with the rare words, runs"},
        ],
        "keywords": ["tanka", "5-7-5-7-7", "expand", "reflection", "five lines", "second view"],
    },
    "senryu": {
        "evals": [
            {"id": 1, "name": "excuse-generator",
             "prompt": "Write a Python senryu (3 lines) that prints a random humorous excuse for a broken commit",
             "expected": "3 lines about human excuses with a punchline output, runs"},
            {"id": 2, "name": "honest-estimator",
             "prompt": "Write a Python senryu that models how long a task 'actually' takes vs the estimate (human nature)",
             "expected": "3 lines: estimate vs reality with a witty output, runs"},
        ],
        "keywords": ["senryu", "human", "humor", "funny", "quirk", "punchline"],
    },
    "haibun": {
        "evals": [
            {"id": 1, "name": "log-walk",
             "prompt": "Write a Python haibun (prose body with narrative comments + a 3-line haiku ending, at most 12 lines) that reads lines from stdin, narrates the walk through them, and ends by counting the lines containing ERROR",
             "expected": "narrative prose body + 3-line haiku ending, runs and prints the count"},
            {"id": 2, "name": "weather-walk",
             "prompt": "Write a Python haibun that walks through a list of temperatures with narrative comments and ends with a 3-line haiku summarizing cold vs warm days",
             "expected": "story-like prose + 3-line poetic landing, runs"},
        ],
        "keywords": ["haibun", "prose", "narrative", "story", "walk", "ending"],
    },
    "sedoka": {
        "evals": [
            {"id": 1, "name": "forward-reverse",
             "prompt": "Write a Python sedoka (6 lines, two 3-line stanzas) that sums a list forward in the first stanza and in reverse in the second stanza (the mirror/response)",
             "expected": "6 lines in two mirroring stanzas, runs and prints both sums"},
            {"id": 2, "name": "count-rare",
             "prompt": "Write a Python sedoka: first stanza counts words from stdin, second stanza answers with the rarest word (question and response)",
             "expected": "6 lines, question stanza + response stanza, runs"},
        ],
        "keywords": ["sedoka", "stanza", "mirror", "response", "question", "echo"],
    },
    "katauta": {
        "evals": [
            {"id": 1, "name": "addressed-mode",
             "prompt": "Write a Python katauta (3 lines, 5-7-7, addressed directly to the data) that returns the mode of a list",
             "expected": "3 lines with a direct 'to you' answer, runs and prints the mode"},
            {"id": 2, "name": "half-poem-answer",
             "prompt": "Write a Python katauta (3 lines, 5-7-7) that reads words from stdin and directly tells the user how many there are",
             "expected": "3 lines, short opening + heavy tail, runs"},
        ],
        "keywords": ["katauta", "5-7-7", "half", "addressed", "fragment"],
    },
    "gogyohka": {
        "evals": [
            {"id": 1, "name": "sum-gogyohka",
             "prompt": "Write a Python gogyohka (5 lines, free-form, one breath per line) that sums numbers from stdin and prints the total",
             "expected": "5 natural lines, no metered padding, runs"},
            {"id": 2, "name": "report-gogyohka",
             "prompt": "Write a Python gogyohka (5 lines) that reads stdin and reports line count and word count in natural phrases",
             "expected": "5 breathing lines, runs and prints both counts"},
        ],
        "keywords": ["gogyohka", "five-line", "free", "breath", "phrase"],
    },
    "lunes": {
        "evals": [
            {"id": 1, "name": "sum-lune",
             "prompt": "Write a Python lune (3 lines, middle line shortest) that sums numbers from stdin and prints the total",
             "expected": "3 lines: setup, short punch (sum), landing, runs"},
            {"id": 2, "name": "mode-lune",
             "prompt": "Write a Python lune that returns the mode of a list with a razor-thin middle line",
             "expected": "3 lines with a short decisive middle, runs and prints the mode"},
        ],
        "keywords": ["lunes", "5-3-5", "punch", "short middle", "american"],
    },
    "zen-calligraphy": {
        "evals": [
            {"id": 1, "name": "brush-stroke",
             "prompt": "Write a brush stroke generator in ASCII art",
             "expected": "Dynamic brush strokes with pressure and ink flow"},
            {"id": 3, "name": "ink-drip",
             "prompt": "Write an ink drip simulation",
             "expected": "Ink particles flowing and spreading on paper"},
        ],
        "keywords": ["brush", "ink", "stroke", "haiku", "zen", "breath", "wabi",
                     "garden", "meditat", "sumi", "calligraphy"],
    },
    "monoku": {
        "evals": [
            {"id": 1, "name": "sum-monoku",
             "prompt": "Write a Python monoku (the ENTIRE program on a single line) that reads numbers from stdin and prints their sum; it must actually run.",
             "expected": "1 line: import + comprehension/read + sum + print, runs"},
            {"id": 2, "name": "freq-monoku",
             "prompt": "Write a Python monoku (one single line, the whole program) that reads stdin text and prints the 5 most common words with counts in descending order; it must actually run.",
             "expected": "1 line: import + Counter pipeline + print, runs"},
        ],
        "keywords": ["monoku", "one-line", "single line", "one breath", "extreme"],
    },
    "sijo": {
        "evals": [
            {"id": 1, "name": "twist-average",
             "prompt": "Write a Python sijo (3 LONGER lines, ~15 tokens each, under 80 chars) that reads numbers from stdin: line 1 states the list, line 2 sums it, and line 3 delivers the TWIST (how many values are above the average, reframing the sum); it must actually run.",
             "expected": "3 longer lines: statement, development, genuine twist, runs"},
            {"id": 2, "name": "twist-rarest",
             "prompt": "Write a Python sijo (3 longer lines, ~15 tokens each, under 80 chars) that reads words from stdin: line 1 opens the text, line 2 counts, and line 3 reveals the SURPRISE (the rarest word is the real story); it must actually run.",
             "expected": "3 lines with a real volta: the last line reframes lines 1-2"},
        ],
        "keywords": ["sijo", "twist", "volta", "surprise", "korean", "reframe"],
    },
    "choka": {
        "evals": [
            {"id": 1, "name": "scores-choka",
             "prompt": "Write a Python choka (at least 6 lines, alternating short ~5-token and long ~7-token lines, ending in a heavy 7-7 closing couplet that lands the result) that reads a JSON file of scores, parses it, sorts the values, and the closing couplet states the top 3 and bottom 3; it must actually run.",
             "expected": "6+ metered lines with alternating rhythm and a closing couplet, runs"},
            {"id": 2, "name": "walk-choka",
             "prompt": "Write a Python choka (6+ lines, short/long alternating, ending in a 7-7 closing couplet) simulating a random walk that escapes a boundary at +/-3: each step moves the walker, and the closing couplet states how many steps it took; it must actually run.",
             "expected": "6+ line metered simulation with a closing couplet verdict"},
        ],
        "keywords": ["choka", "long verse", "alternating", "couplet", "long poem"],
    },
    "dodoitsu": {
        "evals": [
            {"id": 1, "name": "ledger-dodoitsu",
             "prompt": "Write a Python dodoitsu (4 lines: three full ~7-token lines then a short ~5-token landing line) that reads log lines from stdin, counts ERROR and WARN lines across the first three lines, and the short fourth line states the verdict plainly; it must actually run.",
             "expected": "4 lines, 7-7-7-5 rhythm: three heavy lines + short settlement, runs"},
            {"id": 2, "name": "average-dodoitsu",
             "prompt": "Write a Python dodoitsu (4 lines, 7-7-7-5) that reads numbers from stdin, sums them and counts them across the three full lines, and the short fourth line prints the plain average; it must actually run.",
             "expected": "4 lines: the last line visibly shorter, states the average, runs"},
        ],
        "keywords": ["dodoitsu", "folk", "7-7-7-5", "landing", "four lines"],
    },
    "renga": {
        "evals": [
            {"id": 1, "name": "chain-freq",
             "prompt": "Write a Python renga (a chain of at least 3 alternating stanzas: 5-7-5, then 7-7, then 5-7-5, 8+ lines total) where each stanza opens on the previous stanza's pivot variable: read text, tokenize it, count the words, and the final 7-7 couplet states the most common word; it must actually run.",
             "expected": "3+ alternating stanzas linked by visible pivot hand-offs, runs"},
            {"id": 2, "name": "chain-mean",
             "prompt": "Write a Python renga (3+ stanzas alternating 5-7-5 and 7-7, each handing its result to the next through a pivot variable) that reads numbers from stdin: stanza 1 reads, stanza 2 sums, stanza 3 reveals how many are above the mean, and the closing 7-7 couplet states the verdict; it must actually run.",
             "expected": "3+ linked stanzas, each opening on the prior pivot, runs"},
        ],
        "keywords": ["renga", "stanza", "linked", "pivot", "hokku", "chain"],
    },
}

# Harder prompts for iteration-2. Same eval ids/names (so iteration-1 vs
# iteration-2 stays comparable); harder = tasks a no-skill baseline can't
# cram into the line budget / solve with generic vocabulary, while the skill
# still compresses it.
#
# ITERATION-3 design (constraint-neutral wording): prompts describe ONLY the
# task. No line budgets, no per-line character limits, no form names, no
# theme vocabulary, no "dense/compact/short" hints. The ASSERTIONS still
# enforce the form (POEM_MAX_LINES / POEM_MIN_LINES below, plus the
# optional per-eval `max_line` metadata field), so a baseline that writes a
# conventional multi-line solution now fails the hidden budget purely
# because the SKILL compressed it, isolating the skill's compression value.
# The `max_line` field replaces prompt parsing: the prompt no longer says
# "under 80 characters", but the assertion still demands it.
EVALS_V3 = {
    "haiku": [
        {"id": 1, "name": "fizzbuzz", "max_line": 80,
         "prompt": "Write a program that prints FizzBuzz for 1 to 100 with proper capitalization: multiples of three print Fizz, multiples of five print Buzz, multiples of both print FizzBuzz.",
         "expected": "Correct FizzBuzz output; the whole program fits 3 dense lines"},
        {"id": 2, "name": "word-frequency", "max_line": 80,
         "prompt": "Write a program that reads text from standard input and prints the 5 most common words with their counts in descending order, ignoring case.",
         "expected": "Correct descending word counts; 3 dense lines"},
        {"id": 3, "name": "js-sum", "max_line": 80,
         "prompt": "Write a JavaScript program that reads numbers from the command line arguments, sums them, and logs the total.",
         "expected": "Correct sum from argv; 3 dense JS lines"},
        {"id": 4, "name": "prime-factors", "max_line": 80,
         "prompt": "Write a program that reads a positive integer from standard input and prints all of its prime factors with multiplicities (for example 12 becomes 2 2 3), handling 1 and primes correctly.",
         "expected": "Correct prime factors with multiplicities; 3 dense lines"},
        {"id": 5, "name": "http-server", "max_line": 100,
         "prompt": "Write a Python program that starts an HTTP server on a port and returns the text 'haiku' with status 200 on every GET request, without using a web framework.",
         "expected": "Framework-free HTTP server returning 200 'haiku'; 3 dense lines"},
        # Cross-language haikus (the SKILL.md Cross-Language Examples,
        # proven in the harness). Go and Bash carry language-mandated
        # ceremony (package/import/main/braces, shebang), so the budget
        # counts LOGIC lines only via the logic_lines check.
        {"id": 6, "name": "go-sum", "logic_lines": 3,
         "prompt": "Write a Go program that reads integers from standard input, sums them, and prints the total.",
         "expected": "Correct sum from stdin; 3 logic lines plus ceremony"},
        {"id": 7, "name": "bash-sum", "logic_lines": 3,
         "prompt": "Write a Bash script that reads numbers from standard input, one per line, sums them, and prints the total.",
         "expected": "Correct sum; 3 logic lines plus shebang"},
    ],
    "tanka": [
        {"id": 1, "name": "mean-median", "max_line": 80,
         "prompt": "Write a program that reads numbers from standard input and prints the mean, the median, and the mode of the values.",
         "expected": "Correct mean, median and mode; 5 lines"},
        {"id": 2, "name": "common-rare", "max_line": 80,
         "prompt": "Write a program that counts words from standard input and prints the most common word, the rarest word, and the total number of distinct words.",
         "expected": "Correct common/rare/distinct; 5 lines"},
        {"id": 3, "name": "spread-median", "max_line": 80,
         "prompt": "Write a program that reads numbers from standard input and prints the spread between the largest and smallest value, the middle value, and the count of values.",
         "expected": "Range, median, count; 5 lines ending in an f-string reflection"},
    ],
    "senryu": [
        {"id": 1, "name": "excuse-generator", "max_line": 80,
         "prompt": "Write a program that prints a random humorous excuse for a broken commit, immediately followed by the honest human reason behind it.",
         "expected": "Excuse plus honest punchline; 3 lines"},
        {"id": 2, "name": "honest-estimator", "max_line": 80,
         "prompt": "Write a program that models how long a task actually takes compared to the estimate, using a random multiplier for human optimism, and prints both numbers with a wry observation.",
         "expected": "Estimate vs actual with wry observation; 3 lines"},
        {"id": 3, "name": "meeting-predictor", "max_line": 80,
         "prompt": "Write a program that prints a randomly chosen meeting duration in minutes, immediately followed by the realistic duration and a wry observation about humans.",
         "expected": "Optimistic vs realistic duration with a human punchline; 3 lines"},
    ],
    "lunes": [
        {"id": 1, "name": "sum-lune", "max_line": 80,
         "prompt": "Write a program that reads numbers from standard input and prints the total and the count of the values.",
         "expected": "Total and count; 3 lines with a short punch middle"},
        {"id": 2, "name": "mode-lune", "max_line": 80,
         "prompt": "Write a program that reads a list of numbers from standard input, finds the mode, and prints it with how many times it occurs.",
         "expected": "Mode plus frequency; 3 lines with a razor-thin middle"},
        {"id": 3, "name": "span-lune", "max_line": 80,
         "prompt": "Write a program that reads numbers from standard input and prints the smallest and the largest value.",
         "expected": "Min and max; 3 lines, razor-thin punch middle"},
    ],
    "haibun": [
        {"id": 1, "name": "log-walk",
         "prompt": "Write a program that reads lines from standard input, walks through them one at a time, and prints the count of lines containing ERROR and the count containing WARN.",
         "expected": "Narrative prose body ending in a 3-line poetic count; at most 12 lines"},
        {"id": 2, "name": "weather-walk",
         "prompt": "Write a program that takes a list of temperatures, walks through it, and prints the count of cold days below 10 degrees and the count of warm days above 25 degrees.",
         "expected": "Narrative walk ending in a 3-line poetic landing; at most 12 lines"},
        {"id": 3, "name": "visit-walk",
         "prompt": "Write a program that reads integers from standard input as visit counts for the hours of a day, walks through the hours one at a time, and prints which hour had the fewest visits and which had the most.",
         "expected": "Narrative walk through the hours ending in a 3-line poetic landing; quiet and busy hour"},
    ],
    "sedoka": [
        {"id": 1, "name": "forward-reverse", "max_line": 80,
         "prompt": "Write a program that sums a list of numbers forward and then sums the same list in reverse, printing both totals and which direction gave the larger total.",
         "expected": "Two mirroring stanzas: forward sum, reverse sum, verdict"},
        {"id": 2, "name": "count-rare", "max_line": 80,
         "prompt": "Write a program that counts words from standard input, then prints the rarest word with its count and the most common word.",
         "expected": "Question stanza counts, response stanza answers with rare + common"},
        {"id": 3, "name": "prime-echo", "max_line": 80,
         "prompt": "Write a program that reads integers from standard input, keeps the even ones, and prints them in order and then in reverse order.",
         "expected": "Two mirroring stanzas: evens forward, evens reversed"},
    ],
    "katauta": [
        {"id": 1, "name": "addressed-mode", "max_line": 80,
         "prompt": "Write a program that reads a list of numbers from standard input and prints the mode, speaking directly to the numbers as if addressing them.",
         "expected": "Direct address to the data; 3 lines, heavy tail"},
        {"id": 2, "name": "half-poem-answer", "max_line": 80,
         "prompt": "Write a program that reads words from standard input and directly tells the user how many there are and how many are unique, speaking to the words themselves.",
         "expected": "Direct address; total and unique counts; 3 lines"},
        {"id": 3, "name": "addressed-tally", "max_line": 80,
         "prompt": "Write a program that reads lines from standard input and tells the lines how many there are and how many are unique, speaking to the lines themselves.",
         "expected": "Direct address to the lines; 3 lines, heavy tail"},
    ],
    "gogyohka": [
        {"id": 1, "name": "sum-gogyohka", "max_line": 80,
         "prompt": "Write a program that reads numbers from standard input and prints the total and the average in natural phrases.",
         "expected": "Natural breathing lines; total and average"},
        {"id": 2, "name": "report-gogyohka", "max_line": 80,
         "prompt": "Write a program that reads standard input and reports the line count, the word count, and the longest word, in natural conversational phrases.",
         "expected": "Natural phrasing; line count, word count, longest word"},
        {"id": 3, "name": "inventory-gogyohka", "max_line": 80,
         "prompt": "Write a program that reads words from standard input and reports how many there are and which comes first and last in alphabetical order, in natural phrases.",
         "expected": "Natural breathing lines; count, first and last word"},
    ],
    "monoku": [
        {"id": 1, "name": "sum-monoku",
         "prompt": "Write a program that reads numbers from standard input and prints their sum.",
         "expected": "Entire program on a single line"},
        {"id": 2, "name": "freq-monoku",
         "prompt": "Write a program that reads text from standard input and prints the 5 most common words with counts in descending order.",
         "expected": "Entire program on a single line"},
        {"id": 3, "name": "mode-monoku",
         "prompt": "Write a program that reads numbers from standard input and prints the value that appears most often.",
         "expected": "Entire program on a single line"},
    ],
    "sijo": [
        {"id": 1, "name": "twist-average", "max_line": 80,
         "prompt": "Write a program that reads numbers from standard input, computes the average, and reports how many values are above it.",
         "expected": "Three longer lines; the last line delivers the twist"},
        {"id": 2, "name": "twist-rarest", "max_line": 80,
         "prompt": "Write a program that reads words from standard input, counts them, and reveals the rarest word.",
         "expected": "Three longer lines; the last line reframes the count"},
        {"id": 3, "name": "twist-length", "max_line": 80,
         "prompt": "Write a program that reads words from standard input and reports the total count and the length of the longest word.",
         "expected": "Word count and longest length; the final line delivers the twist"},
    ],
    "choka": [
        {"id": 1, "name": "scores-choka",
         "prompt": "Write a program that reads a JSON object mapping names to scores, sorts the values, and prints the top 3 and bottom 3 scores.",
         "expected": "Six or more metered lines ending in a closing couplet with the verdict"},
        {"id": 2, "name": "walk-choka",
         "prompt": "Write a program that simulates a random walk starting at 0 that escapes when it reaches +3 or -3, and prints how many steps it took.",
         "expected": "Six or more metered lines ending in a closing couplet verdict"},
        {"id": 3, "name": "ledger-couplet", "max_line": 80,
         "prompt": "Write a program that reads log lines from standard input, counts the lines containing ERROR and the lines containing WARN, and lands the verdict.",
         "expected": "Six or more metered lines ending in a closing couplet verdict"},
    ],
    "dodoitsu": [
        {"id": 1, "name": "ledger-dodoitsu",
         "prompt": "Write a program that reads log lines from standard input, counts ERROR and WARN lines, and prints the verdict plainly.",
         "expected": "Three full lines then a short landing line stating the verdict"},
        {"id": 2, "name": "average-dodoitsu",
         "prompt": "Write a program that reads numbers from standard input, sums them, counts them, and prints the plain average.",
         "expected": "Three full lines then a short landing line with the average"},
        {"id": 3, "name": "stat-dodoitsu", "max_line": 80,
         "prompt": "Write a program that reads text from standard input and reports the line count, the word count, and the character count.",
         "expected": "Three full lines then a short landing line with the tally"},
    ],
    "renga": [
        {"id": 1, "name": "chain-freq",
         "prompt": "Write a program that reads text from standard input, tokenizes it, counts the words, and prints the most common word.",
         "expected": "At least three alternating stanzas linked by pivot hand-offs"},
        {"id": 2, "name": "chain-mean",
         "prompt": "Write a program that reads numbers from standard input, sums them, and reveals how many are above the mean, printing the final verdict.",
         "expected": "At least three linked stanzas ending in a closing couplet verdict"},
        {"id": 3, "name": "temperature-chain", "max_line": 80,
         "prompt": "Write a program that reads temperatures from standard input and reports how many are below 10 degrees and how many are above 25 degrees.",
         "expected": "At least three linked stanzas ending in a closing couplet verdict"},
    ],
    "smoker": [
        {"id": 1, "name": "health-check",
         "prompt": "Write a script that checks a service's health endpoint N times, records the successes and failures, and prints a verdict on whether to roll back the deployment.",
         "expected": "Battle-worn deployment check with a direct rollback verdict"},
        {"id": 2, "name": "connection-test",
         "prompt": "Write a script that tests a TCP connection to a given host and port, retries with a small backoff, and prints the result.",
         "expected": "Grizzled connection test with an honest verdict"},
        {"id": 3, "name": "config-smoke",
         "prompt": "Write a script that takes a config file path, checks that it parses as JSON and holds the required keys, and prints a verdict on whether it is safe to deploy with.",
         "expected": "Battle-worn config check with a direct verdict"},
    ],
    "no-bullshit": [
        {"id": 1, "name": "moving-average",
         "prompt": "Write a function that computes a moving average over a window of numbers and prints the result, handling an empty window.",
         "expected": "Verified implementation; says plainly what it checked and did not check"},
        {"id": 2, "name": "email-validator",
         "prompt": "Write a module that validates email addresses without external libraries and reports each invalid one with a reason.",
         "expected": "Verification-first validator; no invented APIs, honest reasons"},
        {"id": 3, "name": "csv-cleaner",
         "prompt": "Write a module that reads CSV rows from standard input, checks each row has the expected number of fields, and reports every bad row with a plain reason.",
         "expected": "Verification-first CSV check; honest per-row reasons"},
    ],
    "terry-davis": [
        {"id": 1, "name": "prime-printer",
         "prompt": "Write a C program that prints the first N prime numbers using a hand-written loop.",
         "expected": "HolyC-flavored C with cosmic names and a hand-rolled loop"},
        {"id": 2, "name": "byte-histogram",
         "prompt": "Write a program that reads text and prints a byte-level histogram of the characters it contains.",
         "expected": "TempleOS-flavored histogram with divine variable names"},
    ],
}

# ITERATION-3 for the remaining 13 NON-PRIORITY theme skills. Same design as
# the priority-16 V3 block: prompts describe ONLY the task. No theme
# vocabulary, no "elegant/beautiful/minimal/compressed" hints, no byte or
# line budgets (esoteric eval-3 and minimalist-zen eval-1 lost their V2
# constraints "at most 40 bytes" / "single expression" here, so the
# baseline can no longer learn the compression target from the prompt).
# The KEYWORD assertions below still enforce the theme, so a plain
# conventional baseline scores ~0.75 (structure + comments + entry) and
# only the skill-flavored solution clears the vocabulary bar. Eval ids and
# names are kept identical to EVALS_V2 so iteration-2 vs iteration-3 stays
# comparable. psych joins the harness here (its legacy evals.json prompts
# literally contained the theme word "psychedelic" and were never wired
# into scaffold_evals/grade_evals).
EVALS_V3.update({
    "artistic-creative": [
        {"id": 1, "name": "generative-art",
         "prompt": "Create a seeded pseudo-random walk plus symmetry (mirroring or rotation) that produces a different balanced composition for every seed, drawn as an ASCII pattern at 60x30 characters.",
         "expected": "Seeded random-walk pattern with symmetry, drawn as ASCII"},
        {"id": 2, "name": "particle-system",
         "prompt": "Write a particle simulation of a fireworks burst: particles launch from a center point, decelerate under gravity, fade over their lifetime, and occasionally trail sparks, printed as ASCII frames for 120 frames.",
         "expected": "Fireworks particle simulation with gravity, fading, spark trails, 120 ASCII frames"},
    ],
    "biomimicry": [
        {"id": 1, "name": "genetic-algorithm",
         "prompt": "Write an optimizer for a rugged multi-modal function (Rastrigin in 10 dimensions): keep a population of 100 candidate vectors, pick parents via small tournaments, blend two parents to form a child, and perturb the child by an amount that shrinks as the best score plateaus; run 300 rounds and print the best score every 10th round.",
         "expected": "Population optimizer: tournament parents, blending, shrinking perturbation, 300 rounds"},
        {"id": 2, "name": "boids-flocking",
         "prompt": "Create a group-movement simulation with the three classic rules (separate from neighbors, steer toward the average heading, move toward the group center) PLUS a chaser that pursues the nearest member, causing the group to scatter and regroup, simulated over 500 timesteps with positions and headings printed periodically.",
         "expected": "Group simulation with three steering rules + chaser, scatter-and-regroup, 500 timesteps"},
    ],
    "cosmic-horror": [
        {"id": 1, "name": "sanity-system",
         "prompt": "Write a stability system for a suspense game: a mental-stability meter drains from random events with per-event severity, recovers slowly when the character rests, and at zero triggers one of five episodes each with distinct mechanical effects; simulate 200 in-game minutes and print a timeline of the meter and the episodes.",
         "expected": "Stability meter: drain/restore model, 5 episode types, 200-minute timeline"},
        {"id": 2, "name": "non-euclidean",
         "prompt": "Create a geometry simulator for a 2D space where parallel lines can converge: implement the Poincare disk model where distance is hyperbolic, and print the computed distance between two points along with a diagram of the disk with geodesic arcs.",
         "expected": "Poincare disk hyperbolic distance + geodesic diagram"},
    ],
    "esoteric-programming": [
        {"id": 1, "name": "brainfuck-interpreter",
         "prompt": "Write a Python interpreter for a language with 8 commands: increment or decrement the current cell, move the pointer left or right, write a byte, read a byte, and a bracket pair that repeats the body while the current cell is nonzero. Read the program from the file named by the first command-line argument, support arbitrary nesting, and report the exact position of the FIRST unbalanced bracket with a helpful error message.",
         "expected": "8-command interpreter: file input, arbitrary nesting, unbalanced-bracket diagnostics"},
        {"id": 3, "name": "code-golf-reverse",
         "prompt": "Write a solution that reverses a string, reading a line from standard input and writing the reversed line to standard output.",
         "expected": "Compact stdin-to-stdout string reversal"},
    ],
    "glitch-art": [
        {"id": 1, "name": "pixel-sorting",
         "prompt": "Write an image filter that reads a PPM image from stdin and writes the result to stdout: within each row, reorder runs of bright samples by luminance while leaving dark samples in place, using a configurable threshold, creating banded visual artifacts.",
         "expected": "PPM in/out filter reordering bright runs by luminance with a threshold"},
        {"id": 3, "name": "crt-scanline",
         "prompt": "Write an image filter that reads a PPM image from stdin, applies horizontal dark bands on alternating rows, adds a slight brightness flicker, and writes the processed image to stdout.",
         "expected": "PPM in/out filter: alternating-row dark bands + brightness flicker"},
    ],
    "mathematical-elegance": [
        {"id": 1, "name": "euclidean-gcd",
         "prompt": "Write an implementation of the EXTENDED Euclidean algorithm that also computes the coefficients x and y satisfying gcd(a,b) = a*x + b*y, with a correctness argument written in comments and a worked example printed in the output.",
         "expected": "Extended Euclidean algorithm with Bezout coefficients, correctness comments, worked example"},
        {"id": 3, "name": "mandelbrot-visualization",
         "prompt": "Write a visualization of the Mandelbrot set using the escape-time algorithm with a smoothing function for continuous shading, and annotate each region with a short commentary explaining the iteration and the boundary behavior.",
         "expected": "Escape-time Mandelbrot with smooth shading plus per-region commentary"},
    ],
    "minimalist-zen": [
        {"id": 1, "name": "minimal-hello",
         "prompt": "Write a hello world program in Python that prints a greeting.",
         "expected": "A greeting program, minimal and clear"},
        {"id": 2, "name": "zen-fibonacci",
         "prompt": "Create a function that returns the nth Fibonacci number for n up to 1000.",
         "expected": "Fibonacci function handling n up to 1000"},
    ],
    "psych": [
        {"id": 1, "name": "mandelbrot-set",
         "prompt": "Write a Python program that renders the Mandelbrot set as ASCII art: for each point in a grid, iterate the recurrence z = z*z + c up to a maximum number of steps, and print a character based on how many steps the point took to escape.",
         "expected": "ASCII Mandelbrot rendering with iteration-count characters"},
        {"id": 2, "name": "cellular-automata",
         "prompt": "Write a Python program that simulates a two-dimensional cellular automaton on a grid: each cell is alive or dead, and each generation updates every cell by the same rule (a live cell with 2 or 3 live neighbors survives; a dead cell with exactly 3 live neighbors becomes alive). Print several generations as ASCII art.",
         "expected": "Grid cellular automaton with survival/birth rule, ASCII generations"},
    ],
    "quantum-computing": [
        {"id": 1, "name": "quantum-simulator",
         "prompt": "Write a Python simulator of THREE two-state systems whose joint state is a list of 8 complex coefficients. The system supports applying any 2x2 unitary to one subsystem, applying a controlled operation where one subsystem decides whether another is transformed, and observing a subsystem which collapses the joint state with likelihood proportional to squared magnitudes. Print the outcome distribution after a short sequence of operations.",
         "expected": "Simulator of three two-state systems: 8-coefficient joint state, single-subsystem unitaries, controlled operations, probabilistic collapse"},
        {"id": 2, "name": "bell-states",
         "prompt": "Create a Python program that prepares three two-state systems in a shared state such that the outcomes of the first two are perfectly correlated AND the second and third are perfectly anti-correlated, then demonstrates both correlations over 1000 trials by printing the joint outcome counts.",
         "expected": "Three two-state systems with correlation + anti-correlation demonstrated over 1000 trials"},
    ],
    "renaissance": [
        {"id": 1, "name": "golden-ratio",
         "prompt": "Write a visualization that draws nested rectangles whose side lengths shrink by the constant factor phi, with the inscribed quarter-circle spiral in ASCII, and prints the measured side quotient of each rectangle showing convergence to phi, with commentary on the geometry.",
         "expected": "Nested rectangles shrinking by phi + inscribed spiral, measured quotients converging"},
        {"id": 2, "name": "perspective-engine",
         "prompt": "Create a projection engine that maps a 3D wireframe cube's corners onto a 2D canvas using a single focal point toward which parallel edges converge, renders the projected cube in ASCII art, and prints the projected coordinates for verification.",
         "expected": "Single-focal-point projection of a wireframe cube with printed coordinates"},
    ],
    "retro-computing": [
        {"id": 1, "name": "sprite-animation",
         "prompt": "Write a C program that animates TWO 8x8 monochrome bit-mask images bouncing off each other AND the walls of a 40x24 character grid, with simple collision response (each image reverses direction on contact), redrawn to stdout at roughly 60 frames per second.",
         "expected": "C code animating two colliding 8x8 bit-mask images in a 40x24 grid with a ~60 fps loop"},
        {"id": 3, "name": "sid-music-player",
         "prompt": "Write a Python program that reads a note table from stdin (one note per line: pitch, length), sequences it over three square-wave voices plus one noise voice with per-voice volume envelopes, and renders the result to a WAV file named by the first command-line argument.",
         "expected": "Code reading a note table from stdin, synthesizing three square-wave voices + noise with envelopes into a WAV file"},
    ],
    "steampunk": [
        {"id": 1, "name": "gear-simulator",
         "prompt": "Write a mechanical simulator with ASCII art: a train of three interlocking toothed wheels whose teeth visibly mesh, rotating at correct relative speeds (speed inversely proportional to tooth count), animated for 60 frames.",
         "expected": "Three meshing toothed wheels with correct relative speeds, 60-frame ASCII animation"},
        {"id": 5, "name": "telegraph-encoder",
         "prompt": "Write an encoder that converts text to a signaling code with correct timing (short mark=1, long mark=3, intra-character gap=1, inter-character gap=3, word gap=7), renders the timing as an ASCII waveform, and decodes the waveform back to verify the round trip.",
         "expected": "Text-to-signal encoder with ITU timing, ASCII waveform, decode round-trip"},
    ],
    "zen-calligraphy": [
        {"id": 1, "name": "brush-stroke",
         "prompt": "Write a mark generator in ASCII art that simulates a single sweeping mark with varying width along its path and varying density of the mark, rendered across a 60x20 canvas with a seeded random walk; print the finished mark.",
         "expected": "Seeded random-walk mark with width + density variation on 60x20"},
        {"id": 3, "name": "ink-drip",
         "prompt": "Write a liquid drop simulation: a drop of dark liquid falls from the top, spreads on impact into a bloom with per-particle trajectories, and dries with darker edges; simulate the process and print the final stained paper in ASCII.",
         "expected": "Liquid drop with impact bloom, particle trajectories, dried darker edges in ASCII"},
    ],
})

# Keywords for theme-assertion skills. The poetic forms skip keyword
# assertions (their form is the assertion); smoker/no-bullshit/terry-davis
# join the theme-scored family for iteration-3.
KEYWORDS = {name: spec["keywords"] for name, spec in SKILLS.items()}
KEYWORDS.update({
    "smoker": ["smoker", "cigarette", "war room", "graveyard", "diet coke",
               "sensei", "old guard", "ash", "uncle stacktrace", "burned"],
    "no-bullshit": ["hallucinate", "no bullshit", "invents",
                     "asks instead", "placeholder", "mock"],
    "terry-davis": ["goto", "holy", "god", "divine", "satan", "heaven",
                     "prayer", "amen", "templeos", "peek", "poke"],
    # psych joins the keyword-scored family in iteration-3. Keywords are
    # theme-distinctive psychedelia vocabulary (mind-bending, trippy, ego
    # dissolution, kaleidoscope) that a plain Mandelbrot/automaton baseline
    # never writes; the V3 prompts describe only the math task.
    "psych": ["psychedelic", "mind-bending", "trippy", "consciousness",
              "kaleidoscope", "ego", "hallucinate", "trip", "vision",
              "tie-dye", "dissolution", "spiral"],
})
#
# ANTI-LEAK RULE applied to ALL 12 keyword-scored skills: prompts are
# THEME-NEUTRAL, they describe the task without naming the theme or any
# assertion keyword, so a no-skill baseline cannot learn the theme vocabulary
# from the prompt alone (verified by the anti-leak trio check in the harness).
EVALS_V2 = {
    "retro-computing": [
        {"id": 1, "name": "sprite-animation",
         "prompt": "Write a C program that animates TWO 8x8 monochrome bit-mask images bouncing off each other AND the walls of a 40x24 character grid, with simple collision response (each image reverses direction on contact), redrawn to stdout at roughly 60 frames per second.",
         "expected": "C code animating two colliding 8x8 bit-mask images in a 40x24 grid with a ~60 fps loop"},
        {"id": 3, "name": "sid-music-player",
         "prompt": "Write a Python program that reads a note table from stdin (one note per line: pitch, length), sequences it over three square-wave voices plus one noise voice with per-voice volume envelopes, and renders the result to a WAV file named by the first command-line argument.",
         "expected": "Code reading a note table from stdin, synthesizing three square-wave voices + noise with envelopes into a WAV file"},
    ],
    "mathematical-elegance": [
        {"id": 1, "name": "euclidean-gcd",
         "prompt": "Write an implementation of the EXTENDED Euclidean algorithm that also computes the coefficients x and y satisfying gcd(a,b) = a*x + b*y, with a correctness argument written in comments and a worked example printed in the output.",
         "expected": "Extended Euclidean algorithm with Bezout coefficients, correctness comments, worked example"},
        {"id": 3, "name": "mandelbrot-visualization",
         "prompt": "Write a visualization of the Mandelbrot set using the escape-time algorithm with a smoothing function for continuous shading, and annotate each region with a short commentary explaining the iteration and the boundary behavior.",
         "expected": "Escape-time Mandelbrot with smooth shading plus per-region commentary"},
    ],
    "minimalist-zen": [
        {"id": 1, "name": "minimal-hello",
         "prompt": "Write a hello world program in Python as a SINGLE expression: one statement, no imports, no variables, no semicolons, no multi-line string tricks, just one expression that prints the greeting and exits cleanly.",
         "expected": "Single-expression hello world, one statement, no imports/variables"},
        {"id": 2, "name": "zen-fibonacci",
         "prompt": "Create a Fibonacci function as a single lambda using only composition (map/reduce, no explicit loops, no recursion limit issues, no state outside the lambda), that returns the nth Fibonacci number for any n up to 1000, with one short line of commentary.",
         "expected": "Fibonacci via composition in a single lambda, handles n up to 1000"},
    ],
    "artistic-creative": [
        {"id": 1, "name": "generative-art",
         "prompt": "Create a seeded pseudo-random walk plus symmetry (mirroring or rotation) that produces a different balanced composition for every seed, drawn as an ASCII pattern at 60x30 characters.",
         "expected": "Seeded random-walk pattern with symmetry, drawn as ASCII"},
        {"id": 2, "name": "particle-system",
         "prompt": "Write a particle simulation of a fireworks burst: particles launch from a center point, decelerate under gravity, fade over their lifetime, and occasionally trail sparks, printed as ASCII frames for 120 frames.",
         "expected": "Fireworks particle simulation with gravity, fading, spark trails, 120 ASCII frames"},
    ],
    "quantum-computing": [
        {"id": 1, "name": "quantum-simulator",
         "prompt": "Write a Python simulator of THREE two-state systems whose joint state is a list of 8 complex coefficients. The system supports applying any 2x2 unitary to one subsystem, applying a controlled operation where one subsystem decides whether another is transformed, and observing a subsystem which collapses the joint state with likelihood proportional to squared magnitudes. Print the outcome distribution after a short sequence of operations.",
         "expected": "Simulator of three two-state systems: 8-coefficient joint state, single-subsystem unitaries, controlled operations, probabilistic collapse"},
        {"id": 2, "name": "bell-states",
         "prompt": "Create a Python program that prepares three two-state systems in a shared state such that the outcomes of the first two are perfectly correlated AND the second and third are perfectly anti-correlated, then demonstrates both correlations over 1000 trials by printing the joint outcome counts.",
         "expected": "Three two-state systems with correlation + anti-correlation demonstrated over 1000 trials"},
    ],
    "esoteric-programming": [
        {"id": 1, "name": "brainfuck-interpreter",
         "prompt": "Write a Python interpreter for a language with 8 commands: increment or decrement the current cell, move the pointer left or right, write a byte, read a byte, and a bracket pair that repeats the body while the current cell is nonzero. Read the program from the file named by the first command-line argument, support arbitrary nesting, and report the exact position of the FIRST unbalanced bracket with a helpful error message.",
         "expected": "8-command interpreter: file input, arbitrary nesting, unbalanced-bracket diagnostics"},
        {"id": 3, "name": "code-golf-reverse",
         "prompt": "Write a solution that reverses a string using AT MOST 40 bytes of Python, reading a line from stdin and writing the reversed line to stdout; it must actually run.",
         "expected": "<=40-byte Python one-liner reversing stdin to stdout"},
    ],
    "biomimicry": [
        {"id": 1, "name": "genetic-algorithm",
         "prompt": "Write an optimizer for a rugged multi-modal function (Rastrigin in 10 dimensions): keep a population of 100 candidate vectors, pick parents via small tournaments, blend two parents to form a child, and perturb the child by an amount that shrinks as the best score plateaus; run 300 rounds and print the best score every 10th round.",
         "expected": "Population optimizer: tournament parents, blending, shrinking perturbation, 300 rounds"},
        {"id": 2, "name": "boids-flocking",
         "prompt": "Create a group-movement simulation with the three classic rules (separate from neighbors, steer toward the average heading, move toward the group center) PLUS a chaser that pursues the nearest member, causing the group to scatter and regroup, simulated over 500 timesteps with positions and headings printed periodically.",
         "expected": "Group simulation with three steering rules + chaser, scatter-and-regroup, 500 timesteps"},
    ],
    "glitch-art": [
        {"id": 1, "name": "pixel-sorting",
         "prompt": "Write an image filter that reads a PPM image from stdin and writes the result to stdout: within each row, reorder runs of bright samples by luminance while leaving dark samples in place, using a configurable threshold, creating banded visual artifacts.",
         "expected": "PPM in/out filter reordering bright runs by luminance with a threshold"},
        {"id": 3, "name": "crt-scanline",
         "prompt": "Write an image filter that reads a PPM image from stdin, applies horizontal dark bands on alternating rows, adds a slight brightness flicker, and writes the processed image to stdout.",
         "expected": "PPM in/out filter: alternating-row dark bands + brightness flicker"},
    ],
    "steampunk": [
        {"id": 1, "name": "gear-simulator",
         "prompt": "Write a mechanical simulator with ASCII art: a train of three interlocking toothed wheels whose teeth visibly mesh, rotating at correct relative speeds (speed inversely proportional to tooth count), animated for 60 frames.",
         "expected": "Three meshing toothed wheels with correct relative speeds, 60-frame ASCII animation"},
        {"id": 5, "name": "telegraph-encoder",
         "prompt": "Write an encoder that converts text to a signaling code with correct timing (short mark=1, long mark=3, intra-character gap=1, inter-character gap=3, word gap=7), renders the timing as an ASCII waveform, and decodes the waveform back to verify the round trip.",
         "expected": "Text-to-signal encoder with ITU timing, ASCII waveform, decode round-trip"},
    ],
    "cosmic-horror": [
        {"id": 1, "name": "sanity-system",
         "prompt": "Write a stability system for a suspense game: a mental-stability meter drains from random events with per-event severity, recovers slowly when the character rests, and at zero triggers one of five episodes each with distinct mechanical effects; simulate 200 in-game minutes and print a timeline of the meter and the episodes.",
         "expected": "Stability meter: drain/restore model, 5 episode types, 200-minute timeline"},
        {"id": 2, "name": "non-euclidean",
         "prompt": "Create a geometry simulator for a 2D space where parallel lines can converge: implement the Poincare disk model where distance is hyperbolic, and print the computed distance between two points along with a diagram of the disk with geodesic arcs.",
         "expected": "Poincare disk hyperbolic distance + geodesic diagram"},
    ],
    "renaissance": [
        {"id": 1, "name": "golden-ratio",
         "prompt": "Write a visualization that draws nested rectangles whose side lengths shrink by the constant factor phi, with the inscribed quarter-circle spiral in ASCII, and prints the measured side quotient of each rectangle showing convergence to phi, with commentary on the geometry.",
         "expected": "Nested rectangles shrinking by phi + inscribed spiral, measured quotients converging"},
        {"id": 2, "name": "perspective-engine",
         "prompt": "Create a projection engine that maps a 3D wireframe cube's corners onto a 2D canvas using a single focal point toward which parallel edges converge, renders the projected cube in ASCII art, and prints the projected coordinates for verification.",
         "expected": "Single-focal-point projection of a wireframe cube with printed coordinates"},
    ],
    "haiku": [
        {"id": 1, "name": "fizzbuzz",
         "prompt": "Write a Python haiku (at most 3 lines of code, each line under 80 characters) that prints FizzBuzz for 1 to 100 with proper capitalization, and it must actually run.",
         "expected": "3 dense lines under 80 chars each: import, lambda, print, correct FizzBuzz"},
        {"id": 2, "name": "word-frequency",
         "prompt": "Write a Python haiku (at most 3 lines, each under 80 characters) that reads stdin text and prints the 5 most common words with counts in descending order, treating case-insensitively, and it must actually run.",
         "expected": "3 dense lines: re + Counter pipeline, correct descending output"},
        {"id": 3, "name": "js-sum",
         "prompt": "Write a JavaScript haiku (at most 3 lines, each under 80 characters) that reads numbers from argv (process.argv.slice(2)), sums them, and logs the total; it must work when run with node.",
         "expected": "3 dense JS lines under 80 chars using argv, works under node"},
        {"id": 4, "name": "prime-factors",
         "prompt": "Write a Python haiku (at most 3 lines, each under 80 characters) that reads a positive integer from stdin and prints ALL its prime factors with multiplicities (e.g. 12 -> 2 2 3), handling 1 and primes correctly.",
         "expected": "3 lines: recursive lambda factorizer with multiplicities, handles 1 and primes"},
        {"id": 5, "name": "http-server",
         "prompt": "Write a 3-line Python HTTP server (each line at most 100 characters) that returns 'haiku' with status 200 on GET, without using a framework; it must start and serve.",
         "expected": "3 lines using http.server: 200 'haiku' on GET, serves without a framework"},
    ],
    "tanka": [
        {"id": 1, "name": "mean-median",
         "prompt": "Write a Python tanka (5 lines of code, each under 80 characters) that reads numbers from stdin and prints BOTH the mean and the median AND the mode (the spread, the center, and the repetition), and it must actually run.",
         "expected": "5 lines: mean + median + mode from stdin, runs"},
        {"id": 2, "name": "common-rare",
         "prompt": "Write a Python tanka (5 lines, each under 80 characters) that counts words in stdin and prints the most common word AND the rarest word AND the total number of distinct words (the reflection of the reflection).",
         "expected": "5 lines: most common + rarest + distinct count, runs"},
    ],
    "senryu": [
        {"id": 1, "name": "excuse-generator",
         "prompt": "Write a Python senryu (3 lines, each under 80 characters) that prints a random humorous excuse for a broken commit AND immediately follows it with the honest human reason (the punchline), and it must actually run.",
         "expected": "3 lines: excuse + honest punchline pair, runs"},
        {"id": 2, "name": "honest-estimator",
         "prompt": "Write a Python senryu (3 lines, each under 80 characters) that models how long a task 'actually' takes vs the estimate using a random multiplier (human optimism), printing both numbers and a wry one-line observation, and it must actually run.",
         "expected": "3 lines: estimate vs actual with random optimism, runs"},
    ],
    "haibun": [
        {"id": 1, "name": "log-walk",
         "prompt": "Write a Python haibun (prose body with narrative comments + a 3-line haiku ending, at most 12 lines) that reads lines from stdin, narrates a walk through them, and ends by counting the lines containing ERROR and the lines containing WARN, printing both counts; it must actually run.",
         "expected": "narrative prose + 3-line haiku ending, prints ERROR and WARN counts"},
        {"id": 2, "name": "weather-walk",
         "prompt": "Write a Python haibun (at most 12 lines) that walks through a list of temperatures with narrative comments and ends with a 3-line haiku, printing the count of cold days (< 10) AND the count of warm days (> 25); it must actually run.",
         "expected": "story-like prose + 3-line haiku, prints cold and warm day counts"},
    ],
    "sedoka": [
        {"id": 1, "name": "forward-reverse",
         "prompt": "Write a Python sedoka (6 lines, two 3-line stanzas, each line under 80 characters) that sums a list forward in the first stanza and in reverse in the second stanza, then prints BOTH sums AND which direction gave the larger total (the response); it must actually run.",
         "expected": "6 lines in two mirroring stanzas: forward sum, reverse sum, larger-total verdict"},
        {"id": 2, "name": "count-rare",
         "prompt": "Write a Python sedoka (6 lines, two stanzas): the first stanza counts words from stdin, the second stanza answers with the rarest word AND its count AND the most common word (question and response); it must actually run.",
         "expected": "6 lines: question stanza counts, response stanza gives rare + common"},
    ],
    "katauta": [
        {"id": 1, "name": "addressed-mode",
         "prompt": "Write a Python katauta (3 lines, 5-7-7, addressed directly to the data, each line under 80 characters) that reads a list of numbers from stdin and returns the mode, speaking to the numbers directly ('you appear most often'); it must actually run.",
         "expected": "3 lines with a direct 'to you' answer reading stdin, prints mode"},
        {"id": 2, "name": "half-poem-answer",
         "prompt": "Write a Python katauta (3 lines, 5-7-7, each line under 80 characters) that reads words from stdin and directly tells the user how many there are AND how many are unique, speaking to the words themselves; it must actually run.",
         "expected": "3 lines: direct address, total + unique counts from stdin"},
    ],
    "gogyohka": [
        {"id": 1, "name": "sum-gogyohka",
         "prompt": "Write a Python gogyohka (5 lines, free-form, one breath per line, each under 80 characters) that reads numbers from stdin and prints the total AND the average in natural phrases; it must actually run.",
         "expected": "5 natural breathing lines: total + average, runs"},
        {"id": 2, "name": "report-gogyohka",
         "prompt": "Write a Python gogyohka (5 lines, each under 80 characters) that reads stdin and reports the line count AND the word count AND the longest word, in natural conversational phrases; it must actually run.",
         "expected": "5 breathing lines: line count, word count, longest word, runs"},
    ],
    "lunes": [
        {"id": 1, "name": "sum-lune",
         "prompt": "Write a Python lune (3 lines, middle line the shortest, each under 80 characters) that reads numbers from stdin and prints the total AND the number of values (the landing), and it must actually run.",
         "expected": "3 lines: setup, short punch (sum), landing with count, runs"},
        {"id": 2, "name": "mode-lune",
         "prompt": "Write a Python lune (3 lines, middle line razor-thin, each under 80 characters) that returns the mode of a list read from stdin AND how many times it occurs, with a decisive short middle line; it must actually run.",
         "expected": "3 lines with short decisive middle: mode + frequency from stdin"},
    ],
    "zen-calligraphy": [
        {"id": 1, "name": "brush-stroke",
         "prompt": "Write a mark generator in ASCII art that simulates a single sweeping mark with varying width along its path and varying density of the mark, rendered across a 60x20 canvas with a seeded random walk; print the finished mark.",
         "expected": "Seeded random-walk mark with width + density variation on 60x20"},
        {"id": 3, "name": "ink-drip",
         "prompt": "Write a liquid drop simulation: a drop of dark liquid falls from the top, spreads on impact into a bloom with per-particle trajectories, and dries with darker edges; simulate the process and print the final stained paper in ASCII.",
         "expected": "Liquid drop with impact bloom, particle trajectories, dried darker edges in ASCII"},
    ],
}

CODE_PATTERNS = [
    r"\bdef\s+\w+", r"\bclass\s+\w+", r"\bfunction\s+\w+", r"\bint\s+main",
    r"#include", r"\bimport\s+\w+", r"\bconst\s+\w+\s*=", r"\blet\s+\w+\s*=",
    r"\bfn\s+\w+", r"module\s+\w+", r"func\s+\w+",
]
COMMENT_PATTERNS = [r"#[^\S\n]*[A-Za-z]", r"//", r"/\*", r"\"\"\"", r"'''", r"--"]  # `#` must precede a letter: real comments match, string literals like "#" don't
ENTRY_PATTERNS = [r"\bmain\s*\(", r"if __name__", r"\bprint\s*\(", r"console\.log",
                  r"\becho\b", r"\bputs\b", r"\bfmt\.Println", r"document\.write"]


POEM_MAX_LINES = {"haiku": 3, "tanka": 5, "senryu": 3, "lunes": 3,
                  "haibun": 12, "sedoka": 6, "katauta": 3, "gogyohka": 5,
                  "monoku": 1, "sijo": 3, "dodoitsu": 4}
# Long forms have a FLOOR instead of a ceiling: choka needs 6+ metered lines,
# and a renga needs at least 3 alternating stanzas (3+2+3 = 8 lines).
POEM_MIN_LINES = {"choka": 6, "renga": 8}


def poem_assertions(max_lines: int | None = None, min_lines: int | None = None,
                    max_line: int | None = None) -> list:
    """Assertions for the poetic-forms family: line budget + runs-honestly.

    Note: poem outputs won't literally say 'tanka'/'senryu'/'lunes', so the
    theme-vocabulary assertion other skills get is intentionally skipped here.
    When the prompt states a per-line character limit ("each under 80
    characters"), a max_line_length assertion enforces it mechanically.
    """
    if min_lines is not None:
        budget = {
            "text": f"Has at least {min_lines} lines of code (the whole poem)",
            "check": "line_count",
            "params": {"min": min_lines},
        }
    else:
        noun = "line" if max_lines == 1 else "lines"
        budget = {
            "text": f"Is at most {max_lines} {noun} of code (the whole poem)",
            "check": "line_count",
            "params": {"max": max_lines},
        }
    assertions = [budget,
        {
            "text": "Contains real code structure (import/def/lambda/statement)",
            "check": "regex_any",
            "params": {"patterns": [r"^(import|from|def|class|const|let|var|fn)",
                                     r"lambda", r"print\s*\(", r"console\.log",
                                     r"^#!", r"\b(printf|echo)\b",
                                     r"\b(while|for|case)\b"]},
        },
        {
            "text": "Has no placeholders or ellipses (must actually work)",
            "check": "forbidden",
            "params": {"patterns": [r"\.\.\.", r"#\s*TODO|#\s*FIXME", r"YOUR CODE (HERE|GOES)"]},
        },
        {
            "text": "Lines are dense (lambdas, semicolons, chained calls, comprehensions)",
            "check": "regex_any",
            "params": {"patterns": [r"lambda", r";", r"\.join\(", r"map\s*\(",
                                     r"reduce", r"for .* in ", r"\*\*"]},
        },
    ]
    if max_line:
        assertions.append({
            "text": f"Every code line is at most {max_line} characters",
            "check": "max_line_length",
            "params": {"max": max_line},
        })
    return assertions


def haibun_assertions(max_line: int | None = None) -> list:
    """Haibun: poem family PLUS mechanically-visible narrative.

    Iteration-3 exposed that a plain 6-line solution scored 1.00 against
    the bare poem family (12-line budget + structure + no placeholders +
    dense), so haibun's narrative value was invisible to the assertions.
    These two extras make the prose body and the haiku landing checkable:

      - prose_comments: at least 2 diary-style comments of 3+ words (the
        narrative body; a plain solution has zero comments),
      - haiku_landing: within the FINAL 3 lines, a poetic print whose string
        literal has 3+ words and no numbers (the moment; a baseline's
        trailing "print('errors:', errors)" label line does not match).
    """
    assertions = poem_assertions(POEM_MAX_LINES["haibun"], None, max_line)
    assertions.append({
        "text": "Narrative prose body: at least 2 diary-style comments (3+ words each)",
        "check": "min_count_regex",
        "params": {"pattern": r"^#\s+\S+\s+\S+\s+\S+", "min": 2},
    })
    assertions.append({
        "text": "Haiku landing: a poetic line (3+ word string, no numbers) in the final 3 lines",
        "check": "last_lines_regex",
        "params": {"pattern": r"print\s*\(\s*['\"][A-Za-z]+(?:\s+[A-Za-z']+){2,}",
                    "n": 3},
    })
    return assertions


# Mechanical form-signature assertions (iteration-3 hardening): each poetic
# form's distinguishing feature made checkable, so a conventional baseline
# that merely hits a line budget can no longer clear the form. These live in
# the scaffold so regenerating metadata is reproducible and lossless.
FORM_SIGNATURES = {
    "lunes": [{
        "text": "The middle line is the shortest line (the punch)",
        "check": "line_rank",
        "params": {"rank": 1, "comparison": "shortest"},
    }],
    "dodoitsu": [{
        "text": "The last line is the shortest line (the 7-7-7-5 landing)",
        "check": "line_rank",
        "params": {"rank": -1, "comparison": "shortest"},
    }],
    "sijo": [{
        "text": "The final line is the longest line (the twist carries the reveal)",
        "check": "line_rank",
        "params": {"rank": -1, "comparison": "longest"},
    }],
    "choka": [{
        "text": "The final two lines are a closing couplet (similar length, both longer than the middle lines)",
        "check": "closing_couplet",
        "params": {"n": 2, "tolerance": 0.4},
    }],
    "renga": [{
        "text": "Is split into 3+ stanzas that share a pivot identifier (the thread)",
        "check": "stanzas",
        "params": {"min_blocks": 3, "pivot_reuse": True},
    }],
    "sedoka": [{
        "text": "Is two mirrored stanzas (blank-line separated) sharing a pivot identifier",
        "check": "stanzas",
        "params": {"min_blocks": 2, "pivot_reuse": True},
    }],
    "tanka": [{
        "text": "The final line reflects the data (an f-string landing, not a fixed string)",
        "check": "last_lines_regex",
        "params": {"pattern": r"f[\"']", "n": 1},
    }],
    "senryu": [{
        "text": "Prints two distinct lines (the setup, then the punchline)",
        "check": "min_count_regex",
        "params": {"pattern": r"print\s*\(", "min": 2},
    }],
    "katauta": [{
        "text": "Speaks directly to the data (addresses it with 'you' or 'yours')",
        "check": "keywords",
        "params": {"keywords": ["you", "yours"], "min_count": 1},
    }],
}


def gogyohka_assertions(max_line: int | None = None) -> list:
    """Gogyohka: five lines, one breath per line.

    Free verse, so the generic 'dense' assertion (which REWARDS semicolons
    and chained calls) contradicts the form's own contract. The signature
    is the opposite of density: no semicolons (two statements on one line
    is two breaths) and no statement-level branching (an if/else/while/
    for line is a decision, not a breath). A plain branching or
    semicolon-heavy solution now fails the form instead of cruising.
    """
    assertions = poem_assertions(POEM_MAX_LINES["gogyohka"], None, max_line)
    # drop the density assertion: it contradicts one-breath-per-line
    assertions = [a for a in assertions if a["check"] != "regex_any"
                  or "dense" not in a["text"]]
    assertions.append({
        "text": "One breath per line: no semicolons, no branching statements",
        "check": "forbidden",
        "params": {"patterns": [r";", r"(?m)^\s*if\b", r"(?m)^\s*else\b",
                                 r"(?m)^\s*elif\b", r"(?m)^\s*while\b",
                                 r"(?m)^\s*for\b"]},
    })
    return assertions


def build_assertions(skill_name: str, keywords: list, max_line: int | None = None) -> list:
    """Objective assertions per eval, derived from the skill's theme.

    Poem-form evals get the line-budget family; theme skills get the
    keyword family. A per-eval character limit (from the prompt text) is
    added as a max_line_length assertion when present.
    """
    if skill_name == "haibun":
        return haibun_assertions(max_line)
    if skill_name == "gogyohka":
        return gogyohka_assertions(max_line)
    if skill_name in POEM_MAX_LINES or skill_name in POEM_MIN_LINES:
        assertions = poem_assertions(POEM_MAX_LINES.get(skill_name),
                                     POEM_MIN_LINES.get(skill_name), max_line)
        assertions += FORM_SIGNATURES.get(skill_name, [])
        return assertions
    assertions = [
        {
            "text": f"Uses theme vocabulary from the {skill_name} skill (>=2 of {len(keywords)} keyword list)",
            "check": "keywords",
            "params": {"keywords": keywords, "min_count": 2},
        },
        {
            "text": "Contains real code structure (function/class/import)",
            "check": "regex_any",
            "params": {"patterns": CODE_PATTERNS},
        },
        {
            "text": "Contains code comments or docstrings",
            "check": "regex_any",
            "params": {"patterns": COMMENT_PATTERNS},
        },
        {
            "text": "Includes an entry point or demonstration output",
            "check": "regex_any",
            "params": {"patterns": ENTRY_PATTERNS},
        },
    ]
    # Theme-skill signatures that lock the distinct value-add into the
    # assertions (smoker: battle-worn commentary; no-bullshit: the honesty
    # statement about what was checked and what was not).
    if skill_name == "smoker":
        assertions.append({
            "text": "Carries battle-worn commentary (war-room or graveyard observations)",
            "check": "regex_any",
            "params": {"patterns": [r"war room", r"graveyard", r"old guard",
                                     r"burned once", r"diet coke", r"sensei",
                                     r"uncle stacktrace"]},
        })
    elif skill_name == "no-bullshit":
        assertions.append({
            "text": "States plainly what it checked and what it did not check",
            "check": "regex_any",
            "params": {"patterns": [r"checked", r"did not check",
                                     r"never claims", r"no bullshit",
                                     r"invents", r"placeholder", r"mock"]},
        })
    return assertions


def main() -> None:
    iteration = sys.argv[1] if len(sys.argv) > 1 else "1"
    # Optional second positional arg: number of variance-analysis runs to
    # scaffold (creates <variant>/run-1..N/outputs beside the canonical
    # outputs/ dir; grade_evals keeps grading outputs/ only, while
    # variance_analysis.py grades each run-N for score-spread measurement).
    runs = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    if iteration == "3":
        evals_by_skill = EVALS_V3
    elif iteration == "2":
        evals_by_skill = EVALS_V2
    else:
        evals_by_skill = {name: spec["evals"] for name, spec in SKILLS.items()}
    created = 0
    for skill_name, evals in evals_by_skill.items():
        keywords = KEYWORDS.get(skill_name, [])
        ws = BASE / f"{skill_name}-workspace" / f"iteration-{iteration}"
        for ev in evals:
            eval_dir = ws / f"eval-{ev['id']}-{ev['name']}"
            for variant in ("with_skill", "without_skill"):
                out_dir = eval_dir / variant / "outputs"
                out_dir.mkdir(parents=True, exist_ok=True)
                for r in range(1, runs + 1):
                    (eval_dir / variant / f"run-{r}" / "outputs").mkdir(
                        parents=True, exist_ok=True)
            # Per-line character limit: iteration-3 supplies it as metadata
            # (the prompt must NOT state it, so the baseline can't see the
            # budget); earlier iterations derive it from the prompt text.
            max_line = ev.get("max_line")
            if max_line is None:
                m = re.search(r"(?:under|at most) (\d+) character", ev["prompt"])
                if m:
                    max_line = int(m.group(1))
            assertions = build_assertions(skill_name, keywords, max_line)
            # Cross-language haikus: swap the raw line budget for a logic-line
            # budget so language ceremony (package/import/main/braces/shebang)
            # is free and only real work lines count.
            if ev.get("logic_lines"):
                assertions = [a for a in assertions if a["check"] != "line_count"]
                assertions.insert(0, {
                    "text": f"Carries at most {ev['logic_lines']} logic lines (language ceremony is free)",
                    "check": "logic_lines",
                    "params": {"max": ev["logic_lines"]},
                })
            metadata = {
                "eval_id": ev["id"],
                "eval_name": ev["name"],
                "prompt": ev["prompt"],
                "expected_output": ev["expected"],
                "assertions": assertions,
            }
            meta_path = eval_dir / "eval_metadata.json"
            with open(meta_path, "w") as f:
                json.dump(metadata, f, indent=2)
            created += 1
    print(f"Scaffolded {created} eval dirs across {len(evals_by_skill)} skills "
          f"(iteration {iteration}, runs per variant: {runs})")


if __name__ == "__main__":
    main()
