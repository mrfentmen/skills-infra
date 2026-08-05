# Out-of-Set Cross-Skill Routing Sheet (blind)

Below are ALL 17 skill descriptions. Then 60 prompts, numbered, in a scrambled order.
For each prompt pick the ONE skill whose description best fits the request - or 'none' if no skill fits at all.
This is routing: the winning skill must fire on that prompt and no other skill should.

## Available skills

**choka:** Write code as a choka: the long form of the haiku family - a program of 6 or more lines alternating short and long (5-7-5-7-5-7...) and ending with a heavy 7-7 closing couplet that lands the result. Use this skill when the user wants a LONGER poem-shaped program that still follows strict verse rhythm, a task too big for 3-5 lines but too small for prose, or a step-by-step algorithm metered like the ancient long poems. Make sure to use this skill whenever the user mentions choka, long verse, alternating line rhythm, or wants a multi-step program shaped as a poem with a strong closing couplet. This skill is NOT for 3-line forms (use haiku, senryu, lunes, katauta, or sijo), NOT for 5-line forms (use tanka or gogyohka), NOT for 4-line folk forms (use dodoitsu), NOT for prose-with- verse (use haibun), NOT for linked chains of stanzas (use renga), and NOT for one-line programs (use monoku).

**dodoitsu:** Write code as a dodoitsu: the 4-line folk form of the haiku family - three full lines of work (~7 tokens each) and a short landing line (~5 tokens) that settles the matter like the punchy last verse of a folk song. Use this skill when the user wants a complete working program in four lines with the weight on the first three and a quick, plain- spoken finish - the everyday workhorse of the poetic forms. Make sure to use this skill whenever the user mentions dodoitsu, four-line verse, the folk form, 7-7-7-5 rhythm, or wants a program with three heavy lines and a short closing line. This skill is NOT for 3-line forms (use haiku, senryu, lunes, katauta, or sijo), NOT for 5-line forms (use tanka or gogyohka), NOT for long verse (use choka), NOT for one-line programs (use monoku), and NOT for prose-with-verse (use haibun). For the rest of the poetic family, use: haiku for the 5-7-5 moment, sijo for a twist ending, choka for long alternating verse, and renga for a linked chain of stanzas.

**gogyohka:** Write code as a gogyohka: a 5-line program with no syllable or token counting - five lines, each one natural phrase, one breath per line, free verse for code. Use this skill when the user wants a 5-line program that is free and natural rather than metered, or dense code that breathes. Make sure to use this skill whenever the user mentions gogyohka, five-line poems, free-form five-liners, or one-breath-per-line code. This skill is NOT for the strict 5-7-5-7-7 tanka and NOT for 3-line forms (use haiku, senryu, lunes, or katauta).

**haibun:** Write code as a haibun: a flowing, narrative program (the prose - step-by-step code with story-like comments) that ends in a 3-line dense haiku (the moment). Use this skill when the user wants a program that tells a story about its data, a narrated walkthrough that finishes with a poetic summary, or a report that reads like a travel diary. Make sure to use this skill whenever the user mentions haibun, prose-and-haiku, narrated code, or a story-shaped program with a poetic ending. This skill is NOT for pure 3-line forms (use haiku, senryu, lunes, or katauta) and NOT for strict-meter forms (use tanka or sedoka).

**haiku:** Write code as a haiku: a complete, working program in three lines or fewer, following the 5-7-5 spirit with tokens as the code analog of syllables - a short setup, a dense middle turn, a short landing, and a kigo that names the moment. Use this skill when the user wants ultra-dense, boilerplate-free code that actually runs: 3-line solutions, one- shot scripts, terse functions, compact expressions that do real work. Make sure to use this skill whenever the user mentions code haiku, haiku style code, 5-7-5 code, 3-line programs, dense one-liners, no-boilerplate snippets, or asks to write it in three lines, condense a script, or finish a whole task in a few working lines. This skill is NOT for code golf or shortest-possible code (use esoteric-programming), NOT for minimal architecture across a whole codebase (use minimalist-zen), NOT for production scaffolding or enterprise review (use no-bullshit), and NOT for poetic comments or brush art (use zen-calligraphy). For the rest of the poetic family, use: tanka for a 5-line expanded form with reflection, senryu for a human-nature humor 3-liner with a punchline, lunes for the American 5-3-5 punch form, haibun for prose-with-a-closing-haiku, sedoka for two mirroring 5-7-7 stanzas, katauta for the 5-7-7 half-poem addressed to its subject, and gogyohka for free-form five-liners. For the newer family extremes, use: monoku for the one-line form, sijo for a 3-line twist ending, choka for long alternating verse, dodoitsu for the 4-line folk form, and renga for a linked chain of stanzas.

**katauta:** Write code as a katauta: a 3-line program with the 5-7-7 rhythm - a short opening and a heavier two-line tail - addressed directly to its subject like a half-poem spoken to a lover. Use this skill when the user wants a 3-line program with a long falling ending, or code that speaks directly to its data. Make sure to use this skill whenever the user mentions katauta, katuka, 5-7-7, the half-poem, or a fragment verse addressed to its subject. This skill is NOT for the 5-7-5 forms (use haiku for nature, senryu for humor), NOT for the 5-3-5 form (use lunes), and two katauta make a sedoka when the user wants the pair.

**lunes:** Write code as a lune: a complete, working 3-line program with the American 5-3-5 token rhythm - a short setup, a razor-thin 3-token middle line that is the punch, and a short landing. Use this skill when the user wants a minimal 3-line program with an abrupt decisive middle, or a tiny one-shot where the middle line does exactly one sharp thing. Make sure to use this skill whenever the user mentions lune, lunes, 5-3-5, or wants a very short dense program with a punchy middle line. This skill is NOT for the Japanese 5-7-5 (use haiku), NOT for the 5-line expanded form (use tanka), and NOT for human-humor forms (use senryu).

**monoku:** Write code as a monoku: the ENTIRE working program on a single line - the one-line haiku, a whole task in one breath of code that runs. Use this skill when the user wants an ultra-dense single-line solution, a one-shot script squeezed onto one line, a complete program in one expression, or the extreme of the haiku family. Make sure to use this skill whenever the user mentions monoku, one-line haiku, single-line programs, or asks to write the whole thing on one line. This skill is NOT for 3-line forms (use haiku, senryu, lunes, or katauta), NOT for code golf or shortest-possible trophy code (use esoteric-programming), NOT for minimal architecture across a codebase (use minimalist-zen), and NOT for 5-line forms (use tanka or gogyohka). For the rest of the poetic family, use: sijo for a 3-line Korean twist form, choka for a long alternating verse, dodoitsu for the 4-line folk form, and renga for a linked chain of stanzas.

**no-bullshit:** Write production-minded code with zero hallucination. Enforces a strict cycle: Understand, Inspect, Plan, Implement, Check, Report. Never invents files, functions, APIs, packages, or database tables; never presents mock, fake, or placeholder code as finished; asks instead of guessing; stops after repeated failures; verifies everything. Use this skill when you want honest, reliable, production-ready code without any bullshit, pretending, or guessing. Triggers on requests for: "production code", "real implementation", "no hallucination", "honest coding", "verify before claiming", "no mocks", "production-ready", "don't make things up", "no fake code", "code that actually works". Also triggers when the user expresses frustration with AI making things up. Make sure to use this skill whenever code must be verified, not assumed. This skill is NOT for stylized or themed code (use that theme's skill: retro-computing, quantum-computing, zen-calligraphy...) and NOT for shortest-possible code (use esoteric-programming).

**psych:** Write code that bends the mind: psychedelic algorithms, fractals, cellular automata, and emergent systems that generate complex behavior from simple rules. Use this skill when the user wants trippy, mind-bending, or visually psychedelic code. Triggers on requests for: "psychedelic code", "mind-bending", "trippy", "fractal", "emergent behavior", "cellular automata", "blow my mind", "recursive art", "strange attractors", "chaos theory", "game of life". Also triggers when the user wants complex behavior emerging from simple rules, even without those exact words. Make sure to use this skill whenever the user wants an algorithmic trip: self-organizing, generative, or visually intense. This skill is NOT for genetic or evolutionary algorithms (use biomimicry), NOT for quantum simulators (use quantum-computing), NOT for esoteric languages or code golf (use esoteric-programming), and NOT for abstract generative art without the psychedelic frame (use artistic-creative).

**renga:** Write code as a renga: a linked chain of poem-stanzas that becomes one complete working program - alternating 5-7-5 stanzas (3 lines) and 7-7 couplets (2 lines), where each stanza hands its result to the next through a shared pivot, like the kakekotoba that linked ancient linked-verse. Use this skill when the user wants a multi-part pipeline shaped as linked verse, a program built from stanzas that chain, or the social form of the haiku family - each stanza continues where the last left off. Make sure to use this skill whenever the user mentions renga, linked verse, chain poems, stanza pipelines, alternating 5-7-5 and 7-7 stanzas, or wants code where each part hands off to the next. This skill is NOT for a single 3-line moment (use haiku), NOT for one long alternating poem (use choka), NOT for prose-with-verse (use haibun), and NOT for 4 or 5-line single forms (use dodoitsu, tanka, or gogyohka). For the rest of the poetic family, use: haiku for the single moment, choka for the long alternating poem, and dodoitsu for the 4-line folk form.

**sedoka:** Write code as a sedoka: a 6-line program in two 3-line stanzas (5-7-7 / 5-7-7 tokens) where the second stanza mirrors the first - a question and its answer, a pass and its reverse, a count and its echo. Use this skill when the user wants a mirrored or response-shaped 6-line program. Make sure to use this skill whenever the user mentions sedoka, 6-line poems, two-stanza programs, 5-7-7, or question-and-response code. This skill is NOT for single 3-line stanzas (use haiku, senryu, lunes, or katauta) and NOT for 5-line forms (use tanka or gogyohka).

**senryu:** Write code as a senryu: a complete, working 3-line program with the haiku's 5-7-5 token rhythm but about human nature - humor, quirks, and the comedy of people, not nature and seasons. Use this skill when the user wants a witty 3-line program, a code joke that actually runs, or dense code about users, habits, bugs, and human behavior. Make sure to use this skill whenever the user mentions senryu, funny code, human-nature code, or wants a 3-line program with a punchline. This skill is NOT for nature/season poems (use haiku), NOT for 5-line forms (use tanka), and NOT for the American 5-3-5 form (use lunes). If the user wants the 5-7-7 half-poem, use katauta.

**sijo:** Write code as a sijo: a complete, working 3-line program in the Korean form - three LONGER lines (~15 tokens each) with a strict dramatic structure: line 1 states the theme, line 2 develops it, and line 3 delivers the TWIST, the surprise that reframes the whole task. Use this skill when the user wants a 3-line program whose ending turns the meaning, a solution with a volta or surprise ending, or Korean-style verse in code. Make sure to use this skill whenever the user mentions sijo, twist endings, volta, or wants three longer lines where the last one lands the surprise. This skill is NOT for the 5-7-5 haiku (shorter lines, no twist requirement - use haiku), NOT for humor punchlines (use senryu), NOT for 1-line programs (use monoku), and NOT for 5-line forms (use tanka or gogyohka). For the rest of the poetic family, use: haiku for the 5-7-5 moment, senryu for humor, lunes for the 5-3-5 punch, katauta for the 5-7-7 half-poem, and monoku for the one-line extreme.

**smoker:** Write production-ready code with the voice of a battle-tested senior engineer: direct, no-nonsense, no sugarcoating, code that ships. Use this skill when the user wants battle-tested engineering with a personality: the old guard, the war room, the graveyard shift. Triggers on requests for: "senior engineer style", "battle-tested", "no nonsense", "old guard", "war room code", "graveyard shift", "production sensei", "veteran engineer", "experienced developer". Also triggers when the user wants intimidating-but-useful feedback, or code from someone who has been paged at 3 AM over a demo that shipped. Make sure to use this skill whenever the user wants direct, verified, no-pretending engineering with personality. This skill is NOT for themed or artistic code (use the matching theme skill), NOT for code golf (use esoteric-programming), and NOT for the strict verification cycle without the persona (use no-bullshit).

**tanka:** Write code as a tanka: a complete, working program in five lines that first captures a moment and then expands it - the 5-7-5-7-7 rhythm with tokens as the code analog of syllables (setup, turn, landing, then two expanding lines). Use this skill when the user wants a 5-line dense program, or a solution that shows a result and then its deeper view (mean and median, common and rare, before and after). Make sure to use this skill whenever the user mentions tanka, five-line poems, 5-7-5-7-7, or wants a dense working program with an expanded second view. This skill is NOT for 3-line forms (use haiku, senryu, or lunes) and NOT for code golf (use esoteric-programming).

**terry-davis:** Write code with the spirit of Terry Davis and TempleOS: unconventional, playful, often outrageous, but always working. Use this skill when the user wants code that breaks conventions while staying functional. Triggers on requests for: "Terry Davis style", "TempleOS", "HolyC", "write code like Terry Davis", "cosmic or religious variable names", "divine code", "goto statements", "recursive main", "mad-genius code", "unconventional one-liners". Also triggers when the user wants entertaining, mind- bending, or rule-breaking code on purpose. Make sure to use this skill whenever the user mentions Terry Davis, TempleOS, or HolyC. This skill is NOT for production-ready engineering (use no-bullshit), NOT for psychedelic visuals (use psych), and NOT for shortest-possible golfed code (use esoteric-programming).

## Prompts

1. Six lines split into two stanzas that respond to each other in kind
2. A small utility in as few lines as possible, plain and quiet, doing exactly one thing
3. A three-liner about the absurdity of deadlines, wry and human
4. A face generator whose proportions follow the ancient canon of ideal human form
5. Simulate a colony where simple agents drop a scent trail and follow the strongest one
6. A social poem: many hands, each stanza continues where the last left off - make the hand-off visible in code
7. Write a program as a chain of stanzas, each stanza opening on the variable the previous one handed it, alternating three-line and two-line stanzas
8. A narrated account of the data that ends in a quiet three-line moment
9. Render each glyph as a brush stroke, the ink pooling where the stroke stops
10. I want the most extreme brevity: the entire program on one line, no ceremony at all
11. Three lines where the middle one is brutally short and everything hinges on it
12. Write this to run inside 64KB of memory using only four colors, like hardware from the early eighties
13. Fit this whole computation into one single expression with zero regard for readability
14. Make a video sequence where the compression itself falls apart, blocks smearing sideways across frames
15. Three lines: the first sets the scene, the last lands on a sudden quiet image of evening
16. A short folk-style program: three full lines of work and a one-line verdict
17. Strip this feature down to the fewest moving parts, nothing decorative, nothing extra
18. Generate a visual that folds in on itself forever, patterns spawning from patterns without end
19. A three-line verse that speaks directly to the file it is reading, as if questioning it
20. A meditation app where each brush stroke is drawn as one slow breath
21. Write a five-line program where each line is a single inhale, with no syllable counting at all
22. Just the first half of a question-and-response poem - the question alone, its answer withheld
23. Paint a scene in code where every building recedes toward a single point on the horizon
24. A game mechanic where a character's grip on reality slowly shatters as the level's geometry becomes impossible
25. Evolve a population of candidate solutions where the strong breed and offspring mutate each generation
26. Three lines of code that make a dry joke about how programmers estimate time
27. Set up a nightly cron job that backs up the database and pages someone when it fails
28. I need honest code that ships - if it cannot be verified, do not pretend it works
29. A five-liner that ignores any strict rhythm and simply breathes line to line
30. A simulator where every outcome stays a probability cloud until it is observed
31. Replay a log file's day in flowing sentences, and close with a tiny three-line poem
32. Write a three-line program where the final line inverts everything the first two lines set up - a genuine turn
33. Write a SQL query that finds customers who appear more than once in the table
34. Victorian-era computation where steam itself drives the processor
35. Answer in the voice of someone woken at 3am by a production alert one time too many
36. Four lines total: the first three do the heavy lifting, the last one settles the matter in a short plain sentence
37. Write code suffused with reverence for an ancient, cosmic power that predates all understanding
38. Present this algorithm so its core truth is visible, the reasoning laid fully bare
39. Six lines in two halves, where the second half answers the first exactly
40. A five-line poem where the last two lines deepen the first three
41. Render a machine of polished metal and rotating gears that counts pulses arriving along a wire
42. A long metered poem that reads like an epic - but I still want it to run and print something real
43. Give it to me straight, the way a veteran who has seen every failure mode would
44. Simulate two coins that are neither heads nor tails until someone looks at them
45. Algorithmic art that feels like a hallucination, colors bleeding into impossible shapes
46. A tiny demo scene for a 1986 home computer, complete with the horizontal lines of a CRT
47. Make an artwork where color fields slowly morph under the pull of a strange attractor
48. Five lines: capture the moment in three, then spend two more lines reflecting on it
49. A three-liner in the American style where the middle line is only three tokens long
50. Compose a program that grows flowers procedurally, each petal seeded by randomness, the whole field painting itself onto the display
51. Do this in exactly three working lines, with the middle line carrying the whole task
52. A three-line poem in the Korean tradition with a closing couplet that lands the twist
53. Build a pipeline program of at least eight lines whose line lengths alternate long and short, ending with a two-line summary that states the result
54. Code that feels dictated by a brilliant madman who answers only to God
55. Write this without inventing any library that does not exist, and tell me plainly where you are unsure
56. A program that certifies a deep invariant about recursive geometry
57. Produce the smallest program that, when run, prints out its own source text
58. Condense this whole averaging script down to one physical line - imports, read, compute, print, all of it
59. Turn the failures inside a damaged file into a display worth staring at
60. Write this with the soul of a prophet who believed the machine was a holy temple
