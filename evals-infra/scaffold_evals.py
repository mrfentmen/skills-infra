#!/usr/bin/env python3
"""
Scaffold iteration-1 eval workspaces for the 12 skills that were never
evaluated with real with-skill vs. baseline runs.

For each skill we run 2 representative evals. Each eval gets an
eval_metadata.json containing 4 objective, keyword-based assertions so the
grading step is scriptable and reusable across iterations.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent  # .../skills

# skill -> (evals, theme keywords for assertions)
SKILLS = {
    "retro-computing": {
        "evals": [
            {"id": 1, "name": "sprite-animation",
             "prompt": "Write a Commodore64 style sprite animation in C with direct memory access",
             "expected": "C code using direct video memory, sprite routines, and sound chip programming"},
            {"id": 3, "name": "sid-music-player",
             "prompt": "Write an 8-bit style music player using SID chip emulation",
             "expected": "Code that generates chiptune music with simple waveforms and effects"},
        ],
        "keywords": ["sprite", "chip", "memory", "palette", "8-bit", "sid",
                     "peek", "poke", "raster", "scanline", "c64", "commodore", "pixel"],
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
        "evals": [
            {"id": 1, "name": "quantum-simulator",
             "prompt": "Write a quantum computing simulator with qubits and gates in Python",
             "expected": "Code implementing qubit superposition, measurement, and quantum gates"},
            {"id": 2, "name": "bell-states",
             "prompt": "Create a quantum entanglement demonstration with Bell states",
             "expected": "Code showing entangled qubits and correlation measurements"},
        ],
        "keywords": ["qubit", "superposition", "entangle", "amplitude", "measure",
                     "hadamard", "quantum", "wave function", "probability", "gate"],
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
             "expected": "3 dense lines: import, lambda definition, print/write — produces correct FizzBuzz output"},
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
             "expected": "5 lines: setup, compute mean, then expand with median — runs and prints both"},
            {"id": 2, "name": "common-rare",
             "prompt": "Write a Python tanka that counts words in stdin and prints the most common AND the rarest words (the reflection)",
             "expected": "5 lines: count words, then expand with the rare words — runs"},
        ],
        "keywords": ["tanka", "5-7-5-7-7", "expand", "reflection", "five lines", "second view"],
    },
    "senryu": {
        "evals": [
            {"id": 1, "name": "excuse-generator",
             "prompt": "Write a Python senryu (3 lines) that prints a random humorous excuse for a broken commit",
             "expected": "3 lines about human excuses with a punchline output — runs"},
            {"id": 2, "name": "honest-estimator",
             "prompt": "Write a Python senryu that models how long a task 'actually' takes vs the estimate (human nature)",
             "expected": "3 lines: estimate vs reality with a witty output — runs"},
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
             "expected": "3 lines: setup, short punch (sum), landing — runs"},
            {"id": 2, "name": "mode-lune",
             "prompt": "Write a Python lune that returns the mode of a list with a razor-thin middle line",
             "expected": "3 lines with a short decisive middle — runs and prints the mode"},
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
                  "haibun": 12, "sedoka": 6, "katauta": 3, "gogyohka": 5}


def poem_assertions(max_lines: int) -> list:
    """Assertions for the poetic-forms family: line budget + runs-honestly.

    Note: poem outputs won't literally say 'tanka'/'senryu'/'lunes', so the
    theme-vocabulary assertion other skills get is intentionally skipped here.
    """
    return [
        {
            "text": f"Is at most {max_lines} lines of code (the whole poem)",
            "check": "line_count",
            "params": {"max": max_lines},
        },
        {
            "text": "Contains real code structure (import/def/lambda/statement)",
            "check": "regex_any",
            "params": {"patterns": [r"^(import|from|def|class|const|let|var|fn)",
                                     r"lambda", r"print\s*\(", r"console\.log"]},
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


def build_assertions(skill_name: str, keywords: list) -> list:
    """Four objective assertions per eval, derived from the skill's theme."""
    if skill_name in POEM_MAX_LINES:
        return poem_assertions(POEM_MAX_LINES[skill_name])
    return [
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


def main() -> None:
    created = 0
    for skill_name, spec in SKILLS.items():
        ws = BASE / f"{skill_name}-workspace" / "iteration-1"
        for ev in spec["evals"]:
            eval_dir = ws / f"eval-{ev['id']}-{ev['name']}"
            for variant in ("with_skill", "without_skill"):
                out_dir = eval_dir / variant / "outputs"
                out_dir.mkdir(parents=True, exist_ok=True)
            metadata = {
                "eval_id": ev["id"],
                "eval_name": ev["name"],
                "prompt": ev["prompt"],
                "expected_output": ev["expected"],
                "assertions": build_assertions(skill_name, spec["keywords"]),
            }
            meta_path = eval_dir / "eval_metadata.json"
            with open(meta_path, "w") as f:
                json.dump(metadata, f, indent=2)
            created += 1
    print(f"Scaffolded {created} eval dirs across {len(SKILLS)} skills")


if __name__ == "__main__":
    main()
