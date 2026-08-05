#!/usr/bin/env python3
"""
Enhance every skill's SKILL.md along three axes:

  * Boundaries   - explicit "when NOT to use this skill / use X instead"
                   lines so overlapping skills don't coin-flip at trigger time.
  * Requirements - objective, checkable minimum requirements per output
                   (makes evals meaningful, gives the model a spec).
  * Languages    - one JavaScript + one Rust example per skill so users of
                   any stack get themed guidance (fixes Python-only coverage).
  * Helpers      - a pointer to the bundled shared/ scripts (ascii_canvas,
                   box_drawing, rng) so subagents stop rewriting Bresenham.

Also appends a boundary sentence to each skill's frontmatter description
(descriptions are the primary trigger mechanism).
"""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# per-skill enhancement data
# --------------------------------------------------------------------------
DATA = {
    "terry-davis": {
        "boundary_sentence": "This skill is NOT for practical production code — if the user wants production-ready, honest engineering, use no-bullshit instead; if they want surreal or psychedelic output, use psych.",
        "boundaries": [
            "production-ready, practical engineering without theatrics -> no-bullshit",
            "surreal, trippy, or psychedelic visuals -> psych",
            "minimal, dependency-free tooling -> minimalist-zen",
        ],
        "requirements": [
            "at least 2 cosmic or divine variable/type names (GodPointer, DivineArray, HolyCVar, ...)",
            "at least 1 religious or devotional comment (blessed, holy, temple, repent)",
            "at least 1 unconventional pattern (goto, eval, deep recursion, inline asm, odd indentation)",
            "a working entry point or demonstration",
        ],
        "js": """```javascript
// GOD'S OWN TIMER -- blessed be the stack
const DivineInterval = setInterval(() => {
  // Repent, mortal function
  console.log("HE IS THE WAY");
}, 1000);
```""",
        "rust": """```rust
// TempleOS calling into the void
fn divine_memcpy(src: &[u8]) -> Vec<u8> {
    src.iter().copied().collect() // Amen
}
```""",
    },
    "psych": {
        "boundary_sentence": "This skill is NOT for genetic/evolutionary algorithms (use biomimicry), quantum simulators (use quantum-computing), esoteric languages or code golf (use esoteric-programming), or abstract generative art (use artistic-creative).",
        "boundaries": [
            "genetic / evolutionary algorithms -> biomimicry",
            "quantum simulators, Bell states, qubits -> quantum-computing",
            "esoteric languages, code golf, quines -> esoteric-programming",
            "abstract generative art without a psychedelic frame -> artistic-creative",
            "pure-mathematics elegance with proofs -> mathematical-elegance",
        ],
        "requirements": [
            "at least 1 comment containing one of: psychedelic, mind-bending, trippy, consciousness",
            "at least 1 fractal, recursive, or emergent structure",
            "a visual or colorful output path (print, console, canvas, image)",
        ],
        "js": """```javascript
// Fractal of the mind: each frame a new reality
function hallucinate(x, y, depth) {
  if (depth === 0) return colorWheel(x ^ y);
  return hallucinate(x / 2, y / 2, depth - 1) + hallucinate(-x, y, depth - 1);
}
```""",
        "rust": """```rust
// Consciousness recurses into itself
fn trip(depth: u32, hue: f32) -> f32 {
    if depth == 0 { hue } else { trip(depth - 1, (hue + 1.618) % 1.0) }
}
```""",
    },
    "no-bullshit": {
        "boundary_sentence": "This skill is NOT for stylized or themed code — if the user wants a theme (retro, quantum, zen, ...), use that theme's skill; if they want the shortest possible code, use esoteric-programming.",
        "boundaries": [
            "stylized or themed code -> the matching theme skill (retro-computing, quantum-computing, zen-calligraphy, ...)",
            "shortest-possible / golfed code -> esoteric-programming",
            "artistic or generative output -> artistic-creative",
        ],
        "requirements": [
            "an explicit inspection step: what you checked before writing",
            "a numbered plan",
            "honest verification: what was tested, and what remains unverified",
            "no 'this should work' — every claim must be backed by a check you actually made",
        ],
        "js": """```javascript
// No magic. Check the input, own the failure.
function auth(user, pass) {
  if (!user || !pass) throw new Error("credentials required");
  const ok = verifyAgainstDb(user, pass); // tested, not assumed
  return ok ? issueToken(user) : null;
}
```""",
        "rust": """```rust
// Honest, not clever.
fn login(user: &str, pass: &str) -> Result<Token, Error> {
    if user.is_empty() { return Err(Error::Missing); }
    verify(user, pass) // and only then: claim it works
}
```""",
    },
    "smoker": {
        "boundary_sentence": "This skill is NOT for themed or artistic code (use the matching theme skill) and NOT for code golf (use esoteric-programming); it is for direct, verified, no-pretending engineering.",
        "boundaries": [
            "themed or artistic code -> the matching theme skill",
            "shortest-possible code -> esoteric-programming",
            "polite, diplomatic explanations -> no-bullshit",
        ],
        "requirements": [
            "direct, first-person voice (no hedging)",
            "inspect-first ordering: codebase checked before any code is written",
            "an explicit 'what remains unverified' section",
            "claims grounded in tests you actually ran",
        ],
        "js": """```javascript
// I checked before I wrote anything.
export function notify(users, msg) {
  const online = users.filter(u => u.session); // verified, not guessed
  return Promise.all(online.map(u => u.send(msg)));
}
```""",
        "rust": """```rust
// Ran it. It works. Here's the caveat.
pub fn parse(input: &str) -> Result<Config, String> {
    if input.trim().is_empty() { Err("empty config: untested path".into()) }
    else { Ok(serde_json::from_str(input)?) }
}
```""",
    },
    "retro-computing": {
        "boundary_sentence": "This skill is NOT for CRT glitches or corrupted visuals (use glitch-art), and NOT for abstract generative art (use artistic-creative); it is for 8-bit/DOS-era hardware-flavored code.",
        "boundaries": [
            "CRT glitches, datamosh, corrupted imagery -> glitch-art",
            "abstract generative art -> artistic-creative",
            "modern, dependency-light tooling -> minimalist-zen",
        ],
        "requirements": [
            "a hardware reference: port, register, memory address, or chip name (SID, CIA, VIC, 0xd400, ...)",
            "a limited palette or resolution mention (<= 16 colors, 40 columns, 320x200, ...)",
            "ASCII or terminal output whenever the task is visual",
            "retro vocabulary: poke, raster, sprite, chip, scanline",
        ],
        "js": """```javascript
// 40-column terminal, 16 colors, no excuses
const POKE = (addr, val) => (video[addr & 0x3fff] = val);
function drawSprite(x, y, rows) {
  rows.forEach((row, dy) => row.forEach((bit, dx) => {
    if (bit) POKE(0x0400 + (y + dy) * 40 + (x + dx), 1);
  }));
}
```""",
        "rust": """```rust
// Directly hammering the SID chip like it's 1985
fn poke_sid(reg: u8, val: u8) {
    unsafe { (0xD400 as *mut u8).add(reg as usize).write_volatile(val); }
}
```""",
    },
    "mathematical-elegance": {
        "boundary_sentence": "This skill is NOT for quantum concepts (use quantum-computing), golden-ratio/classical art (use renaissance), or generative visual art (use artistic-creative); it is for mathematically beautiful, proof-aware code.",
        "boundaries": [
            "quantum concepts -> quantum-computing",
            "golden ratio / classical proportion art -> renaissance",
            "generative visual art -> artistic-creative",
        ],
        "requirements": [
            "at least 1 comment stating a proof, invariant, or lemma",
            "pure/functional style where the language allows it",
            "an elegant core algorithm: clean recursion or a closed form",
            "mathematical vocabulary: theorem, invariant, elegance, composition",
        ],
        "js": """```javascript
// gcd(a,b) = gcd(b, a mod b) -- and that's all there is
const gcd = (a, b) => (b === 0 ? a : gcd(b, a % b));
// Invariant: every step preserves the set of common divisors.
```""",
        "rust": """```rust
/// Proof by Euclidean descent: the remainder strictly decreases.
pub fn gcd(mut a: u64, mut b: u64) -> u64 {
    while b != 0 { (a, b) = (b, a % b); }
    a
}
```""",
    },
    "minimalist-zen": {
        "boundary_sentence": "This skill is NOT for ink-brush art or zen-garden visuals (use zen-calligraphy), NOT for extreme code golf (use esoteric-programming), and NOT for retro terminal aesthetics (use retro-computing); it is for minimal, clear code.",
        "boundaries": [
            "ink-brush art, zen garden visuals, haiku comments as art -> zen-calligraphy",
            "extreme code golf -> esoteric-programming",
            "retro terminal aesthetics -> retro-computing",
        ],
        "requirements": [
            "the fewest lines that honestly do the job (no gold-plating)",
            "no unnecessary dependencies",
            "at least 1 zen/breath/quiet comment",
            "the code reads in one breath: a single clear flow",
        ],
        "js": """```javascript
// One idea. Nothing else.
const fib = (n, a = 0, b = 1) => (n === 0 ? a : fib(n - 1, b, a + b));
```""",
        "rust": """```rust
// Stillness: tail recursion, no state.
pub fn fib(n: u64, a: u64, b: u64) -> u64 {
    match n { 0 => a, _ => fib(n - 1, b, a + b) }
}
```""",
    },
    "artistic-creative": {
        "boundary_sentence": "This skill is NOT for glitch/corruption aesthetics (use glitch-art), fractal mathematics with proofs (use mathematical-elegance), or calligraphy/ink aesthetics (use zen-calligraphy); it is for generative visual art.",
        "boundaries": [
            "glitch / corruption aesthetics -> glitch-art",
            "fractal mathematics with proofs -> mathematical-elegance",
            "calligraphy / ink / brush aesthetics -> zen-calligraphy",
        ],
        "requirements": [
            "a generative algorithm (noise, recursion, rules, chaos)",
            "color or visual output handling (palette, canvas, RGB)",
            "at least 1 aesthetic comment (beauty, palette, composition, harmony)",
            "a standalone entry point or render loop",
        ],
        "js": """```javascript
// Paint with math: every pixel a tiny composer
function paint(canvas) {
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++)
    canvas.set(x, y, hsl((x * 0.618 + y * 0.618) % 1, 0.8, 0.5 + 0.5 * Math.sin(x / 40)));
}
```""",
        "rust": """```rust
// Generative noise as pigment
pub fn pigment(x: f32, y: f32) -> [u8; 3] {
    let t = (x * 0.13 + y * 0.07).sin();
    [(t * 127.0 + 127.0) as u8, (x * 2.0 % 255.0) as u8, (y * 2.0 % 255.0) as u8]
}
```""",
    },
    "quantum-computing": {
        "boundary_sentence": "This skill is NOT for psychedelic/emergent aesthetics (use psych) and NOT for pure-classical probability problems; it is for quantum-inspired or quantum-simulating code.",
        "boundaries": [
            "psychedelic / emergent aesthetics -> psych",
            "elegant pure-math code -> mathematical-elegance",
            "classical probability only -> no theme skill needed",
        ],
        "requirements": [
            "a qubit representation with amplitudes (complex numbers or alpha/beta pairs)",
            "at least 1 quantum gate (Hadamard, Pauli, CNOT, phase)",
            "superposition and/or entanglement demonstrated",
            "Dirac notation or wave-function vocabulary in comments (|0>, |1>, |psi>)",
        ],
        "js": """```javascript
// |psi> = a|0> + b|1>
class Qubit {
  constructor() { this.a = [1, 0]; } // amplitudes in |0>, |1>
  hadamard() {
    const [a, b] = this.a;
    this.a = [(a + b) / Math.SQRT2, (a - b) / Math.SQRT2];
  }
}
```""",
        "rust": """```rust
// Superposition until measured
struct Qubit { alpha: f64, beta: f64 }
impl Qubit {
    fn hadamard(&mut self) {
        let (a, b) = (self.alpha, self.beta);
        let s = std::f64::consts::SQRT_2;
        self.alpha = (a + b) / s; self.beta = (a - b) / s;
    }
}
```""",
    },
    "esoteric-programming": {
        "boundary_sentence": "This skill is NOT for obfuscation in the name of security (use a security review) and NOT for readable production code (use no-bullshit); it is for esolangs, code golf, quines, and mind-bending brevity.",
        "boundaries": [
            "obfuscation for security -> security review, not this skill",
            "readable production code -> no-bullshit",
            "psychedelic aesthetics -> psych",
        ],
        "requirements": [
            "an esolang or golf/quine concept named in the output (Brainfuck, Befunge, Malbolge, ...)",
            "code that is appropriately minimal or tricky for the ask (golf, quine, interpreter)",
            "a short comment explaining why the trick works",
        ],
        "js": """```javascript
// Brainfuck: 8 instructions, infinite wonder (compact interpreter)
function bf(code) {
  const m = new Uint8Array(30000); let p = 0, out = "";
  for (let i = 0, d; i < code.length; i++) {
    const c = code[i];
    if (c === "+") m[p]++; if (c === "-") m[p]--;
    if (c === ">") p++; if (c === "<") p--;
    if (c === ".") out += String.fromCharCode(m[p]);
    if (c === "[" && !m[p]) { d = 1; while (d) { i++; if (code[i] === "[") d++; if (code[i] === "]") d--; } }
    if (c === "]" && m[p])  { d = 1; while (d) { i--; if (code[i] === "]") d++; if (code[i] === "[") d--; } }
  }
  return out;
}
```""",
        "rust": """```rust
// Reverse a string: the boring, honest way (the golfed one is darker)
fn rev(s: &str) -> String { s.chars().rev().collect() }
```""",
    },
    "biomimicry": {
        "boundary_sentence": "This skill is NOT for psychedelic/emergent aesthetics (use psych) — it is for algorithms modeled on life: evolution, swarms, neural nets, ecosystems.",
        "boundaries": [
            "psychedelic / emergent aesthetics -> psych",
            "pure-math elegance -> mathematical-elegance",
        ],
        "requirements": [
            "evolution vocabulary (selection, crossover, mutation, fitness) or swarm vocabulary (separation, alignment, cohesion)",
            "a population / agent / organism structure",
            "at least 1 nature-metaphor comment",
        ],
        "js": """```javascript
// Evolution is a search, not a design
function evolve(pop, fitness, gens) {
  for (let g = 0; g < gens; g++) {
    pop = pop.map(x => ({ x, fit: fitness(x) }))
             .sort((a, b) => b.fit - a.fit)
             .slice(0, 10)
             .flatMap(p => [p.x, mutate(p.x), crossover(p.x, pop[0].x)]);
  }
  return pop[0];
}
```""",
        "rust": """```rust
// Selection pressure: keep the fittest, discard the rest
pub fn select<T>(mut pop: Vec<(T, f64)>, k: usize) -> Vec<T> {
    pop.sort_by(|a, b| b.1.total_cmp(&a.1));
    pop.into_iter().take(k).map(|(t, _)| t).collect()
}
```""",
    },
    "glitch-art": {
        "boundary_sentence": "This skill is NOT for intentional pixel-art generators (use retro-computing or artistic-creative) — it is for breaking images/data on purpose and loving the artifacts.",
        "boundaries": [
            "intentional pixel art generators -> retro-computing or artistic-creative",
            "abstract generative art -> artistic-creative",
            "8-bit hardware code -> retro-computing",
        ],
        "requirements": [
            "glitch or corruption vocabulary (glitch, corrupt, artifact, bend)",
            "a pixel or data manipulation function (sort, swap, XOR, byte-bend)",
            "artifact-producing visual output (ASCII, image rows, scanlines)",
        ],
        "js": """```javascript
// Sort pixels, destroy the image, love the artifact
function pixelSort(img) {
  for (let y = 0; y < img.h; y++) {
    img.writeRow(y, img.row(y).sort((a, b) => a.luma() - b.luma()));
  }
}
```""",
        "rust": """```rust
// Corruption as an art medium
pub fn bend(data: &mut [u8]) {
    for chunk in data.chunks_mut(512) { chunk.swap(0, chunk.len() - 1); }
}
```""",
    },
    "steampunk": {
        "boundary_sentence": "This skill is NOT for 8-bit retro computing (use retro-computing) or Victorian horror (use cosmic-horror); it is for brass-and-steam mechanical code.",
        "boundaries": [
            "8-bit / DOS-era computing -> retro-computing",
            "Victorian horror / madness -> cosmic-horror",
            "minimal modern tooling -> minimalist-zen",
        ],
        "requirements": [
            "mechanical vocabulary: gear, cog, brass, steam, clockwork",
            "at least 1 Victorian reference (Babbage, Lovelace, telegraph, Analytical Engine)",
            "an ASCII mechanism or gauge when the task is visual",
            "mechanical-metaphor comments",
        ],
        "js": """```javascript
// One gear turns another -- the empire runs on ratios
class Gear {
  constructor(teeth) { this.teeth = teeth; this.angle = 0; this.linked = []; }
  turn(deg) {
    this.angle += deg;
    this.linked.forEach(([g, r]) => g.turn(-deg * r));
  }
}
```""",
        "rust": """```rust
// Brass, steam, and the Analytical Engine's ghost
pub struct Gear { teeth: u32, angle: f64 }
impl Gear { pub fn turn(&mut self, deg: f64) { self.angle = (self.angle + deg) % 360.0; } }
```""",
    },
    "cosmic-horror": {
        "boundary_sentence": "This skill is NOT for general game AI (that is just game logic) and NOT for abstract generative art (use artistic-creative); it is for dread, madness, and the unknowable.",
        "boundaries": [
            "general game AI without horror framing -> not this skill",
            "abstract generative art -> artistic-creative",
            "Victorian mechanical aesthetics -> steampunk",
        ],
        "requirements": [
            "sanity / madness or dread vocabulary",
            "at least 1 cosmic-horror concept (eldritch, abyss, unknowable, non-Euclidean)",
            "unsettling atmospheric commentary or flavor text",
        ],
        "js": """```javascript
// Sanity is a resource, and it is finite
class Sanity {
  constructor() { this.value = 100; this.shattered = false; }
  witness(horror) {
    this.value -= horror.impact;
    if (this.value <= 0) this.shattered = true;
  }
}
```""",
        "rust": """```rust
// The abyss returns your gaze -- track the cost
pub struct Sanity { pub value: i32 }
impl Sanity { pub fn witness(&mut self, dread: i32) -> bool {
    self.value -= dread; self.value <= 0
} }
```""",
    },
    "renaissance": {
        "boundary_sentence": "This skill is NOT for pure-mathematics elegance (use mathematical-elegance) and NOT for generative art without classical framing (use artistic-creative); it is for classical proportion, perspective, and harmony.",
        "boundaries": [
            "pure-math elegance -> mathematical-elegance",
            "generative art without classical framing -> artistic-creative",
        ],
        "requirements": [
            "a golden ratio (phi) or Fibonacci reference",
            "proportion, perspective, or classical vocabulary (vanishing point, Vitruvian, harmony)",
            "visual output when the task is visual",
            "classical commentary (da Vinci, Vitruvian, the canon of proportion)",
        ],
        "js": """```javascript
// phi is everywhere if you look
const PHI = (1 + Math.sqrt(5)) / 2;
function goldenRect(n, x, y, w, h) {
  if (n === 0) return;
  rect(x, y, w, h);
  goldenRect(n - 1, x + w / PHI, y, w / PHI, h / PHI);
}
```""",
        "rust": """```rust
// Project the world through a vanishing point
pub fn project(x: f64, y: f64, z: f64, f: f64) -> (f64, f64) { (x * f / z, y * f / z) }
```""",
    },
    "zen-calligraphy": {
        "boundary_sentence": "This skill is NOT for minimal code (use minimalist-zen) and NOT for mechanical/steampunk aesthetics (use steampunk); it is for brush, ink, and meditative simplicity as art.",
        "boundaries": [
            "minimal code, not minimal art -> minimalist-zen",
            "mechanical / brass aesthetics -> steampunk",
            "retro hardware -> retro-computing",
        ],
        "requirements": [
            "at least 1 haiku-format comment (5-7-5 syllables)",
            "a brush stroke rendered with ink-density characters (█ ▓ ▒ ░)",
            "zen vocabulary: brush, ink, breath, wabi-sabi, sumi-e",
        ],
        "js": """```javascript
// One stroke, one breath
const stroke = (canvas, x0, y0, x1, y1, pressure) => {
  const chars = [' ', '░', '▒', '▓', '█'];
  line(canvas, x0, y0, x1, y1, (x, y) => {
    canvas[y][x] = chars[Math.round(pressure * 4)];
  });
};
```""",
        "rust": """```rust
// Haiku: 5-7-5, even in the type system
pub struct Haiku(pub [&'static str; 3]);
impl Haiku {
    pub fn about_code() -> Self {
        Haiku(["bugs hide in the dark", "patient debugging reveals", "logic flows like stream"])
    }
}
```""",
    },
}

BOUNDARIES_BLOCK = """## Boundaries — when NOT to use this skill (use a different skill instead)

This skill is **not for** every request in its neighborhood. When the user
asks for one of the following, **instead use** the listed skill — the goal is
that two skills never coin-flip on the same prompt:

- {items}

The point of these lines is not to be restrictive — it is so that two skills
never coin-flip on the same prompt. If two skills could both claim a request,
pick the one whose name matches the dominant theme and say so in your reply.

"""

REQUIREMENTS_BLOCK = """## Minimum Requirements (checkable)

Every deliverable produced with this skill should be gradeable. You must
include ALL of the following so a reviewer can check them without judgment
calls:

{items}

These requirements exist because a theme without a spec produces vibes, not
output. They also keep the skill's own evaluations meaningful.

"""

CROSS_LANG_BLOCK = """## Cross-Language Examples

The patterns above are Python-first, but the theme is language-agnostic. Here
is the same spirit in JavaScript and Rust:

{js}

{rust}

If the user is working in another language (Go, C, Bash, TypeScript, ...),
translate the same patterns — the theme lives in structure and vocabulary, not
in one language.

"""

HELPERS_BLOCK = """## Bundled Helpers

This skill shares a small toolkit with the other themed skills. When your
output needs ASCII rendering, line drawing, decorative headers, or randomness,
reuse these instead of rewriting them from scratch:

- `shared/ascii_canvas.py` — ASCII canvas with Bresenham lines, circles,
  rectangles, and ink-density characters (█ ▓ ▒ ░)
- `shared/box_drawing.py` — box-drawing headers and sections (╔══╗ ║ ╚══╝)
- `shared/rng.py` — seeded RNG, gaussian/choice helpers, and value noise

Reference them from the code you produce (copy the relevant function into the
answer, or point to the file) so every themed skill outputs consistent,
non-reinvented helpers.

"""


def patch_description(text: str, sentence: str) -> str:
    """Append a boundary sentence to the frontmatter description block.

    Idempotent: if the sentence is already present, returns text unchanged.
    Preserves everything after the frontmatter (the body).
    """
    m = re.search(r"^(---\s*\n)(.*?)(\n---)", text, re.DOTALL)
    if not m:
        return text
    fm = m.group(2)
    # Hardening: only trust the match if it looks like real frontmatter.
    # Without this, a stray --- line inside the body would match and the
    # file would be truncated again.
    if not (re.search(r"(?m)^\s*name\s*:", fm)
            and re.search(r"(?m)^\s*description\s*:", fm)):
        return text
    if sentence.strip() in fm:
        return text  # already patched
    lines = fm.split("\n")
    # find last indented line (description continuation) before next key
    last_indent = None
    for i, line in enumerate(lines):
        if line.startswith("  ") and not line.strip().startswith("#"):
            last_indent = i
    if last_indent is None:
        return text
    lines.insert(last_indent + 1, f"  {sentence}")
    return m.group(1) + "\n".join(lines) + m.group(3) + text[m.end():]


def insert_block(text: str, block: str) -> str:
    """Insert a section before '## When to Use' (or after the title).

    Idempotent: no-op if the Boundaries section already exists, so re-running
    the enhancer never duplicates sections.
    """
    if "## Boundaries —" in text:
        return text
    m = re.search(r"(?m)^## When to Use", text)
    if m:
        return text[:m.start()] + block + "\n" + text[m.start():]
    m = re.search(r"(?m)^# .+\n", text)
    if m:
        return text[:m.end()] + "\n" + block + text[m.end():]
    return text + "\n" + block


def main() -> None:
    patched = 0
    for skill, data in DATA.items():
        path = BASE / skill / "SKILL.md"
        if not path.exists():
            print(f"SKIP {skill}: no SKILL.md")
            continue
        text = path.read_text()

        boundary_items = "\n".join(f"- {b}" for b in data["boundaries"])
        req_items = "\n".join(f"- {r}" for r in data["requirements"])

        # boundaries + requirements go together, before "When to Use"
        combined = (BOUNDARIES_BLOCK.format(items=boundary_items)
                    + "\n" + REQUIREMENTS_BLOCK.format(items=req_items))
        text = insert_block(text, combined)

        # cross-language + helpers go at the end (idempotent)
        text = text.rstrip() + "\n\n"
        if "## Cross-Language Examples" not in text:
            text += CROSS_LANG_BLOCK.format(js=data["js"], rust=data["rust"])
        if "## Bundled Helpers" not in text:
            text += HELPERS_BLOCK

        text = patch_description(text, data["boundary_sentence"])
        path.write_text(text)
        patched += 1
        print(f"patched {skill}")
    print(f"Patched {patched} skills")


if __name__ == "__main__":
    main()
