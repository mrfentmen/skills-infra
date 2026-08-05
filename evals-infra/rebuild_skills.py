#!/usr/bin/env python3
"""
Rebuild the body content of SKILL.md files whose bodies were destroyed by a
bug in an earlier enhancement pass. The frontmatter (name + description) is
still intact on disk and is preserved exactly; only the markdown body below
the frontmatter is regenerated, following the original skill template.

Run:  python3 evals-infra/rebuild_skills.py
"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def bullets(items):
    return "\n".join(f"- {i}" for i in items)


def patterns(plist):
    out = []
    for heading, code in plist:
        out.append(f"### {heading}\n```python\n{code}\n```")
    return "\n\n".join(out)


def build_body(spec):
    name = spec["name"]
    return f"""# {name} Skill

{spec['tagline']}

## Philosophy

"{spec['quote']}"

The {spec['subject']} mindset:
{bullets(spec['principles'])}

## Core Patterns

{patterns(spec['patterns'])}

## When to Use {name} Patterns

Use {spec['subject']} code when:
{bullets(spec['when_use'])}

## The {name} Aesthetic

Write code that:
{bullets(spec['aesthetic'])}

## Examples of {name} Beauty

{bullets(spec['examples'])}

## The {name} Promise

Remember: "{spec['promise']}"
"""


SPECS = {
    "retro-computing": {
        "name": "Retro Computing",
        "subject": "retro computing",
        "tagline": "Return to the era of 8-bit wonder! This skill writes code that feels like it's running on a Commodore 64, a DOS terminal, or a boot sector — constrained hardware, direct memory, and chiptune soul.",
        "quote": "640K ought to be enough for anybody. — folklore of the 8-bit age",
        "principles": [
            "**Hardware constraints**: think in kilobytes, cycles, and pixels",
            "**Direct control**: peek and poke your way through memory",
            "**Pixel aesthetics**: limited palettes, scanlines, and sprites",
            "**Chip music**: waveforms and SID-style synthesis",
            "**Nostalgic craft**: code you could ship on a floppy disk",
        ],
        "patterns": [
            ("Sprite Engine", """class SpriteEngine:
    \"\"\"Direct video-memory sprite rendering, C64 style.\"\"\"
    def __init__(self, width=40, height=25):
        self.vram = [0] * (width * height)   # character screen RAM
        self.colors = [0] * (width * height)
        self.width, self.height = width, height

    def poke(self, addr, value):
        self.vram[addr & 0x3FF] = value & 0xFF  # 10-bit screen RAM

    def peek(self, addr):
        return self.vram[addr & 0x3FF]

    def draw_sprite(self, x, y, rows):
        for dy, row in enumerate(rows):
            for dx, bit in enumerate(row):
                if bit:
                    self.poke(y * self.width + x + dx, 1)"""),
            ("SID Chip Synth", """class SidSynth:
    \"\"\"A tiny SID-style chiptune voice: waveform, envelope, rate.\"\"\"
    def __init__(self, waveform="square"):
        self.freq = 440
        self.volume = 15          # 4-bit master volume, like the real SID
        self.envelope = [0, 15, 12, 8, 4, 0]
        self.waveform = waveform
        self.phase = 0

    def tick(self, step=1):
        self.phase = (self.phase + step) % 256
        if self.waveform == "square":
            return self.volume if self.phase < 128 else 0
        if self.waveform == "noise":
            return (self.phase * 7) % (self.volume + 1)
        return (self.phase * self.volume) // 255"""),
            ("Pixel Artist", """PALETTE = ["black", "white", "red", "cyan", "purple", "green",
            "blue", "yellow", "orange", "brown", "pink", "dark_grey",
            "grey", "light_green", "light_blue", "light_grey"]  # C64 16 colors

def pixelate(data, width, height, palette=PALETTE):
    \"\"\"Quantize an image down to the classic 16-color palette.\"\"\"
    out = []
    for y in range(height):
        row = []
        for x in range(width):
            r, g, b = data[y][x]
            row.append(min(palette, key=lambda c: color_distance(c, (r, g, b))))
        out.append(row)
    return out"""),
        ],
        "when_use": [
            "creating sprite animations and direct-memory demos",
            "building DOS-style text adventures with simple parsers",
            "writing chiptune players and SID emulations",
            "generating pixel art with limited palettes",
            "simulating old hardware and emulator cores",
        ],
        "aesthetic": [
            "uses hardware vocabulary: poke, peek, raster, sprite, chip, scanline",
            "respects constraints: limited palettes, low resolution, small memory",
            "references real chips and ports (SID, CIA, VIC, 0xd400)",
            "renders output in ASCII or terminal-friendly form",
            "celebrates the nostalgia of floppies and boot screens",
        ],
        "examples": [
            "**Sprite Demos**: bouncing sprites with collision and 2x2 expansion",
            "**Text Adventures**: parser games with inventory and torch timers",
            "**SID Players**: chiptune covers with pulse waves and arpeggios",
            "**Pixel Art**: 16-color generators with dithering",
            "**Emulator Cores**: minimal arcade-game interpreters",
        ],
        "promise": "the 8-bit age proved that constraints breed creativity. Write code that respects the hardware and it will sing.",
    },
    "mathematical-elegance": {
        "name": "Mathematical Elegance",
        "subject": "mathematically elegant",
        "tagline": "Code as mathematical poetry — where each function is a theorem and every loop an elegant descent.",
        "quote": "The elegance of mathematics is not in its difficulty, but in its inevitability.",
        "principles": [
            "**Purity**: functions without side effects, results without surprises",
            "**Minimal assumptions**: solve the problem, not the universe",
            "**Proofs as comments**: explain why, not just what",
            "**Composition**: small exact pieces assembled into larger truths",
            "**Generality**: an algorithm that works for all inputs is beautiful",
        ],
        "patterns": [
            ("Euclidean GCD", """def gcd(a, b):
    \"\"\"Euclidean algorithm.
    Invariant: gcd(a, b) == gcd(b, a % b) for b != 0.
    The remainder strictly decreases, so the descent terminates.\"\"\"
    while b:
        a, b = b, a % b
    return a"""),
            ("Functional Quicksort", """def quicksort(xs):
    \"\"\"Pure quicksort.
    Claim: every element left of the pivot is <= it, every element
    right is >= it, and both sides are strictly smaller instances.\"\"\"
    if len(xs) <= 1:
        return xs
    pivot = xs[len(xs) // 2]
    left = [x for x in xs if x < pivot]
    mid = [x for x in xs if x == pivot]
    right = [x for x in xs if x > pivot]
    return quicksort(left) + mid + quicksort(right)"""),
            ("Mandelbrot Commentary", """def mandelbrot(c, max_iter=100):
    \"\"\"Membership in the Mandelbrot set.
    z_{n+1} = z_n^2 + c. If |z_n| escapes 2, c is not in the set.
    The boundary is where order gives way to chaos — infinite
    complexity from one quadratic equation.\"\"\"
    z = 0j
    for n in range(max_iter):
        z = z * z + c
        if abs(z) > 2:
            return n
    return max_iter"""),
            ("Tower of Hanoi", """def hanoi(n, source, target, spare):
    \"\"\"Move n disks. Insight: to free the largest disk, first move
    n-1 disks onto the spare peg — a recursive reduction with a
    one-line invariant.\"\"\"
    if n == 0:
        return
    hanoi(n - 1, source, spare, target)
    print(f"move disk {n}: {source} -> {target}")
    hanoi(n - 1, spare, target, source)"""),
        ],
        "when_use": [
            "writing algorithms with proofs of correctness in comments",
            "implementing pure functional data structures",
            "visualizing mathematical objects beautifully (Mandelbrot, spirals)",
            "solving classics elegantly (GCD, quicksort, Hanoi)",
            "any task where the code itself should read like a theorem",
        ],
        "aesthetic": [
            "includes proofs, invariants, or lemmas as comments",
            "prefers pure functions and immutable data",
            "names variables after their mathematical role (n, a, b, c, z)",
            "chooses the simplest correct expression over the clever one",
            "documents complexity in Big-O terms",
        ],
        "examples": [
            "**Proof-Carried GCD**: Euclidean descent with invariants",
            "**Functional Quicksort**: divide-and-conquer made pure",
            "**Mandelbrot Views**: escape-time renders with mathematical captions",
            "**List Algebras**: map, fold, and unfold as composition",
            "**Hanoi Insight**: recursion with a one-line explanation",
        ],
        "promise": "elegance is the shortest path from the problem to the truth. Write code that a mathematician would nod at.",
    },
    "minimalist-zen": {
        "name": "Minimalist Zen",
        "subject": "minimalist",
        "tagline": "Write the fewest lines that say everything — code as stillness.",
        "quote": "If you can't explain it simply, you don't understand it well enough. — Einstein, probably",
        "principles": [
            "**Essentialism**: if a line can go, it should go",
            "**Clarity over cleverness**: obvious beats impressive",
            "**Space**: what you don't write matters as much as what you do",
            "**No gold-plating**: the task, done, nothing extra",
            "**One breath**: the code reads in a single flow",
        ],
        "patterns": [
            ("Minimal Hello", """print("hello")  # nothing more was needed"""),
            ("Zen Fibonacci", """def fib(n, a=0, b=1):
    \"\"\"Tail recursion. No state, no noise.\"\"\"
    return a if n == 0 else fib(n - 1, b, a + b)"""),
            ("Quiet Sort", """def sort(xs):
    \"\"\"Insertion sort: the quietest quadratic.\"\"\"
    for i in range(1, len(xs)):
        while i and xs[i] < xs[i - 1]:
            xs[i], xs[i - 1] = xs[i - 1], xs[i]
            i -= 1
    return xs"""),
            ("Tiny HTTP Server", """from http.server import BaseHTTPRequestHandler, HTTPServer

class QuietHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

HTTPServer(("", 8000), QuietHandler).serve_forever()"""),
        ],
        "when_use": [
            "writing minimal hello worlds and tiny utilities",
            "implementing clean recursive functions",
            "building small servers with no dependencies",
            "processing data in a clear, linear pipeline",
            "any task where simplicity is the point",
        ],
        "aesthetic": [
            "uses the fewest lines that honestly do the job",
            "avoids unnecessary dependencies and abstractions",
            "includes one quiet, zen-flavored comment at most",
            "keeps functions to a single clear flow",
            "leaves whitespace as part of the design",
        ],
        "examples": [
            "**Minimal Hello**: one line, no ceremony",
            "**Zen Fibonacci**: tail recursion as meditation",
            "**Quiet Sorts**: small, readable, correct",
            "**Tiny Servers**: zero-dependency HTTP in ten lines",
            "**Clear Pipelines**: data flowing like water",
        ],
        "promise": "every line you delete is a bug that cannot happen. Write the smallest honest program.",
    },
    "artistic-creative": {
        "name": "Artistic Creative",
        "subject": "artistic",
        "tagline": "Code as canvas — generative art, particle light, and the beauty of emergence.",
        "quote": "Computers are magnificent tools for the realization of our dreams. — a kinder motto",
        "principles": [
            "**Emergence**: complex beauty from simple rules",
            "**Noise as pigment**: randomness shaped by intent",
            "**Color as emotion**: palettes are feelings",
            "**Motion**: art that breathes, drifts, and settles",
            "**Craft**: every pixel placed on purpose or by glorious accident",
        ],
        "patterns": [
            ("Flow Field Painting", """import math, random

def flow_field(width, height, seed=42):
    \"\"\"A flow field: each cell bends the pen's path.\"\"\"
    rnd = random.Random(seed)
    return [[rnd.uniform(0, 2 * math.pi) for _ in range(width)]
            for _ in range(height)]

def paint(canvas, field, steps=400):
    x, y = 0.5, 0.5
    for _ in range(steps):
        angle = field[int(y * (len(field) - 1))][int(x * (len(field[0]) - 1))]
        x += math.cos(angle) * 0.02
        y += math.sin(angle) * 0.02
        canvas.set(x, y, hue=angle / (2 * math.pi))"""),
            ("Particle System", """class Particle:
    \"\"\"A mote of light with a life and a drift.\"\"\"
    def __init__(self, x, y, vx, vy, life):
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.life = life

def update(particles, dt=1):
    for p in particles:
        p.x += p.vx * dt
        p.y += p.vy * dt
        p.vy += 0.02 * dt       # gentle gravity
        p.life -= 0.01 * dt
    return [p for p in particles if p.life > 0]"""),
            ("Procedural Texture", """def procedural_texture(x, y, seed=7):
    \"\"\"Turbulent value noise: wood, marble, or a planet's skin.\"\"\"
    n = value_noise(x, y, scale=0.05, seed=seed)
    n += 0.5 * value_noise(x * 2, y * 2, scale=0.05, seed=seed + 1)
    return n / 1.5"""),
        ],
        "when_use": [
            "creating generative art and abstract patterns",
            "simulating natural phenomena beautifully (particles, wind, fire)",
            "building musical or audio visualizations",
            "writing interactive art pieces",
            "generating procedural textures and landscapes",
        ],
        "aesthetic": [
            "uses a generative algorithm: noise, recursion, rules, chaos",
            "handles color and visual output (palettes, RGB, canvas)",
            "adds at least one aesthetic comment (beauty, palette, composition)",
            "provides a standalone entry point or render loop",
            "names things like an artist, not an engineer",
        ],
        "examples": [
            "**Generative Art**: flow fields, symmetry, and emergent patterns",
            "**Particle Systems**: fire, snow, and the aurora in code",
            "**Music Visualizers**: sound made visible",
            "**Interactive Pieces**: art that answers the mouse",
            "**Procedural Textures**: infinite worlds from one function",
        ],
        "promise": "the screen is a canvas and the algorithm is the brush. Make something you want to look at.",
    },
    "esoteric-programming": {
        "name": "Esoteric Programming",
        "subject": "esoteric",
        "tagline": "Programming languages as performance art — Brainfuck, Befunge, Malbolge, and the glorious one-liner.",
        "quote": "Any sufficiently advanced esolang is indistinguishable from magic.",
        "principles": [
            "**Brevity**: say it in as few tokens as possible",
            "**Mind-bending**: make the reader question their assumptions",
            "**Constraints**: limits are the medium",
            "**Trickery with purpose**: every trick should teach something",
            "**Fun**: this is play, not production",
        ],
        "patterns": [
            ("Brainfuck Interpreter", """def brainfuck(code, tape_size=30000):
    \"\"\"The classic: 8 instructions, an infinite tape, your sanity.\"\"\"
    tape = [0] * tape_size
    ptr = pc = 0
    out = []
    while pc < len(code):
        c = code[pc]
        if c == "+": tape[ptr] = (tape[ptr] + 1) % 256
        elif c == "-": tape[ptr] = (tape[ptr] - 1) % 256
        elif c == ">": ptr += 1
        elif c == "<": ptr -= 1
        elif c == ".": out.append(chr(tape[ptr]))
        elif c == "[" and tape[ptr] == 0:
            depth = 1
            while depth:
                pc += 1
                if code[pc] == "[": depth += 1
                if code[pc] == "]": depth -= 1
        elif c == "]" and tape[ptr] != 0:
            depth = 1
            while depth:
                pc -= 1
                if code[pc] == "]": depth += 1
                if code[pc] == "[": depth -= 1
        pc += 1
    return "".join(out)"""),
            ("Code Golf Reverse", """rev = lambda s: s[::-1]  # 20 characters. can we do better? sure, but why."""),
            ("Quine", """s = "s = %r; print(s %% s)"; print(s % s)"""),
            ("Obfuscated Adder", """# two plus two, the hard way
(print)((((1)))+((lambda: 0 and 2)() if False else (2)))"""),
        ],
        "when_use": [
            "writing interpreters for esoteric languages",
            "showing hello world in Brainfuck, Befunge, or Malbolge",
            "code golf: the shortest solution wins",
            "writing quines and self-replicating programs",
            "obfuscating code as a puzzle, not for security",
        ],
        "aesthetic": [
            "names the esolang or concept in the output",
            "keeps code appropriately minimal or tricky for the ask",
            "explains the trick in a short comment",
            "celebrates constraint over comfort",
            "never obfuscates for security reasons",
        ],
        "examples": [
            "**Brainfuck Interpreters**: 8 instructions, infinite wonder",
            "**Hello Worlds**: the same greeting in five impossible languages",
            "**Golfed Reversals**: reversing strings in 20 characters",
            "**Quines**: programs that print themselves",
            "**Obfuscated Calculators**: 2+2 the long way around",
        ],
        "promise": "the constraints are the point. The tighter the cage, the more beautiful the escape.",
    },
    "biomimicry": {
        "name": "Biomimicry",
        "subject": "biomimetic",
        "tagline": "Algorithms borrowed from life — evolution, swarms, and the wisdom of organisms.",
        "quote": "Nature has had billions of years to debug its algorithms.",
        "principles": [
            "**Evolution**: selection, crossover, mutation, fitness",
            "**Emergence**: intelligence from simple local rules",
            "**Adaptation**: systems that respond to their environment",
            "**Decentralization**: no leader, all cells follow the same rules",
            "**Resilience**: graceful degradation instead of brittle correctness",
        ],
        "patterns": [
            ("Genetic Algorithm", """import random

def genetic_algorithm(fitness, population, gens=50, rate=0.1):
    for _ in range(gens):
        scored = sorted(population, key=fitness, reverse=True)
        elite = scored[:10]                 # selection
        children = []
        while len(children) < len(scored):
            a, b = random.sample(elite, 2)  # crossover
            child = (a + b) / 2
            if random.random() < rate:
                child += random.gauss(0, 0.1)  # mutation
            children.append(child)
        population = elite + children
    return max(population, key=fitness)"""),
            ("Boids Flocking", """def boid_rules(boids):
    \"\"\"Separation, alignment, cohesion -- three forces, one flock.\"\"\"
    for b in boids:
        sep = vec(0, 0); ali = vec(0, 0); coh = vec(0, 0); n = 0
        for o in boids:
            if o is b: continue
            d = dist(b.pos, o.pos)
            if d < 25: sep -= (o.pos - b.pos).normalized() / max(d, 0.01)
            if d < 60: ali += o.vel; coh += o.pos; n += 1
        if n:
            b.vel += (sep * 1.5 + (ali / n - b.vel) * 0.05
                      + (coh / n - b.pos) * 0.01)"""),
            ("Lotka-Volterra", """def step(prey, predator, dt=0.01, a=1.0, b=0.1, c=0.1, d=0.05):
    \"\"\"The classic dance of the lynx and the hare.\"\"\"
    dp = prey * (a - b * predator) * dt
    dd = -predator * (c - d * prey) * dt
    return prey + dp, predator + dd"""),
        ],
        "when_use": [
            "optimizing functions with genetic algorithms",
            "simulating flocks, herds, and swarms",
            "implementing neural networks from scratch",
            "finding paths with ant colony optimization",
            "modeling ecosystems and population dynamics",
        ],
        "aesthetic": [
            "uses evolution vocabulary: selection, crossover, mutation, fitness",
            "uses swarm vocabulary: separation, alignment, cohesion",
            "structures code around populations and agents",
            "includes at least one nature-metaphor comment",
            "prefers emergence over central control",
        ],
        "examples": [
            "**Genetic Optimizers**: evolution as a search strategy",
            "**Boids**: a flock with three simple forces",
            "**Tiny Neural Nets**: learning from scratch",
            "**Ant Colonies**: pheromones and good-enough paths",
            "**Ecosystems**: predators, prey, and the cycles of life",
        ],
        "promise": "evolution is the ultimate engineer. Borrow its patience and you can optimize almost anything.",
    },
    "glitch-art": {
        "name": "Glitch Art",
        "subject": "glitch",
        "tagline": "Break it beautifully — pixel sorting, data bending, and the aesthetic of corruption.",
        "quote": "Art is the error in the signal.",
        "principles": [
            "**Corruption as medium**: break files on purpose",
            "**Artifacts as aesthetics**: compression noise is beautiful",
            "**Order to chaos**: start structured, end sublime",
            "**Imperfection**: the glitch is the signature",
            "**Serendipity**: embrace what the machine does wrong",
        ],
        "patterns": [
            ("Pixel Sorting", """def pixel_sort(image, threshold=0.5):
    \"\"\"Sort runs of pixels by brightness between hard edges.\"\"\"
    for y in range(image.height):
        row = [image.get(x, y) for x in range(image.width)]
        runs, run = [], []
        for px in row:
            if brightness(px) > threshold:
                run.append(px)
            elif run:
                run.sort(key=brightness)   # the glitch
                runs.extend(run); run = []
        if run:
            run.sort(key=brightness); runs.extend(run)
        for x, px in enumerate(runs):
            image.set(x, y, px)"""),
            ("Data Bending", """import random

def bend(data, strength=0.01, seed=3):
    \"\"\"Corrupt bytes with purpose: swap, invert, repeat.\"\"\"
    rnd = random.Random(seed)
    out = bytearray(data)
    for i in range(len(out)):
        if rnd.random() < strength:
            out[i] ^= 0xFF if rnd.random() < 0.5 else rnd.randint(0, 255)
    return bytes(out)"""),
            ("CRT Scanlines", """def crt_scanlines(frame):
    \"\"\"Darken alternate rows and smear -- hello, 60 Hz.\"\"\"
    out = []
    for y, row in enumerate(frame):
        if y % 2 == 0:
            row = [c * 0.6 for c in row]
        out.append(row)
    return out"""),
        ],
        "when_use": [
            "sorting pixels by brightness for glitch effects",
            "bending image and audio files into art",
            "generating CRT and scanline effects",
            "creating interference and moiré patterns",
            "simulating datamosh and compression artifacts",
        ],
        "aesthetic": [
            "uses glitch or corruption vocabulary",
            "includes a pixel or data manipulation function",
            "produces artifacts: ASCII, image rows, scanlines",
            "embraces randomness and serendipity",
            "explains what the corruption is doing to the signal",
        ],
        "examples": [
            "**Pixel Sorting**: brightness becomes composition",
            "**Data Bending**: BMPs and WAVs as raw material",
            "**CRT Effects**: scanlines, bloom, and screen burn",
            "**Interference**: moiré from two frequencies",
            "**Datamosh**: motion artifacts from compressed frames",
        ],
        "promise": "perfection is overrated. The right amount of wrong is what makes it art.",
    },
    "cosmic-horror": {
        "name": "Cosmic Horror",
        "subject": "cosmic horror",
        "tagline": "Write code that whispers from the abyss — sanity meters, impossible geometry, and the dread of the infinite.",
        "quote": "That is not dead which can eternal lie.",
        "principles": [
            "**Dread**: atmosphere over jump scares",
            "**The unknown**: answers are scarier than questions",
            "**Sanity as a resource**: knowledge costs",
            "**Impossible spaces**: geometry that should not work",
            "**Scale**: the universe is indifferent",
        ],
        "patterns": [
            ("Sanity System", """class Sanity:
    \"\"\"Your grip on reality, as a number.\"\"\"
    def __init__(self, start=100):
        self.value = start
        self.shattered = False

    def witness(self, horror):
        \"\"\"The mind takes damage from what it cannot hold.\"\"\"
        self.value -= horror.impact
        if self.value <= 0:
            self.shattered = True
        return self.shattered"""),
            ("Non-Euclidean Space", """def warp(x, y, z, strength=0.1):
    \"\"\"A doorway that folds space: the hallway is longer inside.\"\"\"
    r2 = x * x + y * y + z * z
    f = 1 + strength * r2
    return x * f, y * f, z * f"""),
            ("Forbidden Tome", """class ForbiddenTome:
    \"\"\"Reading costs sanity. Some pages should stay unread.\"\"\"
    def __init__(self, pages):
        self.pages = pages
        self.read_index = 0

    def read(self, reader):
        if self.read_index >= len(self.pages):
            return None
        page = self.pages[self.read_index]
        self.read_index += 1
        reader.sanity.witness(horror=page.dread)
        return page.text"""),
        ],
        "when_use": [
            "building sanity systems for horror games",
            "simulating non-Euclidean geometry and impossible spaces",
            "writing forbidden-knowledge mechanics with costs",
            "creating unsettling, reality-bending AI",
            "generating cosmic encounters with dread",
        ],
        "aesthetic": [
            "uses sanity, madness, or dread vocabulary",
            "references eldritch, abyss, unknowable, or non-Euclidean concepts",
            "adds unsettling atmospheric commentary or flavor text",
            "treats knowledge as dangerous",
            "keeps the horror implied, not shown",
        ],
        "examples": [
            "**Sanity Systems**: witnessing the wrong thing costs you",
            "**Impossible Geometry**: hallways that fold into themselves",
            "**Forbidden Tomes**: books that read you back",
            "**Eldritch AI**: assistants whose answers are a little too true",
            "**Encounter Generators**: procedurally grown dread",
        ],
        "promise": "the oldest and strongest kind of fear is fear of the unknown. Code that respects that is unforgettable.",
    },
    "renaissance": {
        "name": "Renaissance",
        "subject": "renaissance",
        "tagline": "Code as classical art — the golden ratio, one-point perspective, and the harmony of proportion.",
        "quote": "Simplicity is the ultimate sophistication. — Leonardo da Vinci",
        "principles": [
            "**Proportion**: everything relates to everything by ratio",
            "**Harmony**: parts that agree with the whole",
            "**Perspective**: rendering depth with a vanishing point",
            "**Observation**: draw from nature, measure twice",
            "**Craft**: patient, deliberate construction",
        ],
        "patterns": [
            ("Golden Ratio Generator", """PHI = (1 + 5 ** 0.5) / 2

def golden_rectangles(n, x=0, y=0, size=1.0):
    \"\"\"Nested golden rectangles: each is the previous divided by phi.\"\"\"
    for _ in range(n):
        yield x, y, size, size / PHI
        x += size / PHI
        size /= PHI"""),
            ("Perspective Engine", """def project(point, eye, canvas):
    \"\"\"3D to 2D: everything converges on the vanishing point.\"\"\"
    x, y, z = point
    f = eye / (eye + z)              # foreshortening
    return (x * f + canvas.w / 2, y * f + canvas.h / 2)"""),
            ("Vitruvian Proportions", """def vitruvian(height_cm):
    \"\"\"The canon of proportion: the body as a module system.\"\"\"
    return {
        "arm_span": height_cm,             # equal to height
        "head_height": height_cm / 8,
        "hand_length": height_cm / 10,
        "foot_length": height_cm / 7,
        "navel_height": height_cm / PHI,   # the golden cut
    }"""),
        ],
        "when_use": [
            "visualizing golden ratios and Fibonacci spirals",
            "building perspective drawing engines",
            "calculating classical body proportions",
            "creating Leonardo-style notebooks and studies",
            "generating mathematically classical art",
        ],
        "aesthetic": [
            "references the golden ratio or Fibonacci",
            "uses proportion, perspective, or classical vocabulary",
            "produces visual output when the task is visual",
            "cites da Vinci, Vitruvius, or the canon of proportion",
            "measures things against classical rules",
        ],
        "examples": [
            "**Golden Ratio Views**: spirals and rectangles from phi",
            "**Perspective Engines**: vanishing points in code",
            "**Vitruvian Calculators**: the body as a module system",
            "**Codex Notebooks**: observations and sketches as code",
            "**Classical Art**: proportion-driven composition",
        ],
        "promise": "beauty is proportion made visible. Measure carefully and the code composes itself.",
    },
}


def extract_frontmatter(path: Path):
    text = path.read_text(errors="ignore")
    m = re.match(r"^(---\s*\n.*?\n---)", text, re.DOTALL)
    if not m:
        return None
    fm = m.group(1)
    # Only trust the match if it is real frontmatter (has name + description).
    if not (re.search(r"(?m)^\s*name\s*:", fm)
            and re.search(r"(?m)^\s*description\s*:", fm)):
        return None
    return fm


def main() -> None:
    rebuilt = 0
    for skill, spec in SPECS.items():
        path = BASE / skill / "SKILL.md"
        if not path.exists():
            print(f"SKIP {skill}: no SKILL.md")
            continue
        fm = extract_frontmatter(path)
        if not fm:
            print(f"SKIP {skill}: no frontmatter to preserve")
            continue
        body = build_body(spec)
        path.write_text(fm + "\n\n" + body)
        rebuilt += 1
        print(f"rebuilt {skill}")
    print(f"Rebuilt {rebuilt} skills")


if __name__ == "__main__":
    main()
