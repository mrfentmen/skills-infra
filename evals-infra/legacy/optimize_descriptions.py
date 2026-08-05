#!/usr/bin/env python3
"""Script to optimize all skill descriptions for better triggering"""

import os
import re

# Optimized descriptions for all 16 skills
optimized_descriptions = {
    "terry-davis": 'Writes unconventional, creative code inspired by Terry Davis\'s HolyC and TempleOS style. Use this skill when the user wants code that\'s playful, surprising, and breaks conventions while still being functional. Triggers on requests for "Terry Davis style", "HolyC style", "creative code", "unconventional code", "TempleOS style", or "write code like Terry Davis". Also triggers when the user wants variable names with cosmic/religious themes, goto spaghetti, recursive main functions, or obfuscated one-liners. Always use this skill when the user mentions Terry Davis, TempleOS, or HolyC. Make sure to use this skill whenever the user wants code that\'s entertaining, mind-bending, or breaks traditional programming norms. Also triggers for: "write code like a crazy person", "esoteric programming", "code that breaks all rules", "religious variable names", "goto statements", "recursive main", "obfuscated code", "direct hardware access", "anti-bloat code", "minimalist but crazy", "code that makes you laugh", "unconventional algorithms", "TempleOS inspired", "HolyC style Python/C/JavaScript", "Terry Davis philosophy", "divine code", "sacred algorithms", "CIA surveillance code", "glow in dark variables", "Satan buffer".',
    
    "psych": 'Writes code with mind-bending algorithms, recursion, and unconventional control flow. Use this skill when the user wants psychedelic programming: fractals, cellular automata, genetic algorithms, esoteric languages, infinite loops, or mind-bending logic. Triggers on requests for "psychedelic code", "mind-bending algorithms", "trippy code", "fractal code", "recursive art", "cellular automata", "genetic algorithms", "esoteric programming", or "write code that blows my mind". Also triggers when the user wants code that\'s visually or logically psychedelic, even if they don\'t use those exact words. Make sure to use this skill whenever the user wants code that\'s algorithmic, emergent, or demonstrates complex behavior from simple rules. Also triggers for: "code that evolves", "self-organizing code", "emergent behavior", "complex systems from simple rules", "fractal generation", "recursive patterns", "cellular automata simulation", "genetic programming", "evolutionary algorithms", "esoteric languages", "brainfuck", "malbolge", "whitespace", "befunge", "quine", "self-replicating program", "meta-circular evaluator", "quantum computing simulation", "infinite data structures", "lazy evaluation", "stream processing", "particle systems", "procedural generation", "chaos theory", "strange attractors", "mandelbrot set", "julia set", "sierpinski triangle", "koch snowflake", "dragon curve", "L-systems", "game of life", "langtons ant", "wireworld", "brians brain", "rule 110", "rule 30".',
    
    "no-bullshit": 'Writes production-minded code with zero hallucination. Enforces a strict cycle: Understand, Inspect, Plan, Implement, Check, Report. Never invents files, functions, APIs, packages, or database tables. Never presents mock, fake, or placeholder code as finished. Asks instead of guessing. Stops after repeated failures. Verifies everything. Use this skill when you want honest, reliable, production-ready code without any bullshit, pretending, or guessing. Triggers on requests for "production code", "real implementation", "no hallucination", "honest coding", "verify before claiming", "no mocks", "production-ready", or when the user wants code that actually works. Also triggers when the user expresses frustration with AI making things up or presenting fake implementations as real. Also triggers for: "don\'t make things up", "stop hallucinating", "actually check the code", "verify before you claim", "no fake code", "real implementation only", "production code only", "don\'t guess", "ask instead of guessing", "stop pretending", "no placeholder code", "no demo code", "actually test it", "run the tests", "don\'t invent APIs", "check the package.json", "inspect the codebase first", "read before writing", "don\'t change unrelated code", "stop after two failures", "explain the dead end", "what\'s missing", "I need more information", "can\'t implement without knowing", "what\'s the API contract", "what\'s the database schema", "which provider", "where are the keys".',
    
    "smoker": 'Writes production-ready code with the voice of a battle-tested senior engineer who runs on cigarettes, Diet Coke, and disappointment. Combines a memorable persona with concrete coding rules. The personality creates the voice, the rules create the behavior. Use this skill when you want code written by someone who has seen every shortcut fail and wants production code, not demos, guesses, or excuses. Triggers on requests for "senior engineer style", "production code", "battle-tested", "experienced developer", "no nonsense", "real implementation", or when the user wants code from someone who has been paged at 3 AM because someone shipped a demo instead of a real implementation. Also triggers when the user wants intimidating but useful feedback, not randomly insulting responses. Also triggers for: "old guard style", "war room code", "graveyard shift", "production sensei", "uncle stacktrace", "the maintainer", "surgeon style", "gremlin style", "battle-hardened code", "no excuses code", "no demos", "no mocks", "no placeholders", "actually test it", "run the tests", "verify before claiming", "stop guessing", "ask instead of guessing", "don\'t invent APIs", "check the package.json", "inspect the codebase", "read before writing", "don\'t change unrelated code", "stop after two failures", "explain the dead end", "what\'s missing", "I need more information", "can\'t implement without knowing", "what\'s the API contract", "what\'s the database schema", "which provider", "where are the keys", "don\'t sugarcoat", "be direct", "no fluff", "no tutorials unless asked", "intimidating but useful", "battle-tested senior", "20 years experience", "paged at 3 AM", "cleaned up other people\'s messes".',
    
    "retro-computing": 'Writes code inspired by retro computing eras: 8-bit, DOS, early Macintosh, Commodore64, etc. Use this skill when the user wants code that\'s nostalgic, vintage, and reminiscent of early computing. Triggers on requests for "retro computing", "8-bit style", "DOS era", "Commodore64", "vintage code", "old school programming", "retro game", "pixel art code", "assembly language", "BASIC style", "old computer style", "vintage programming", "nostalgic code", "retro aesthetic". Make sure to use this skill whenever the user wants code that captures the spirit of early computing, with constraints of old hardware, limited memory, and simple graphics.',
    
    "mathematical-elegance": 'Writes code that emphasizes mathematical beauty, elegance, and purity. Use this skill when the user wants code that\'s mathematically elegant, aesthetically pleasing, and demonstrates deep mathematical understanding. Triggers on requests for "mathematical elegance", "beautiful code", "elegant algorithm", "mathematical beauty", "pure functions", "functional elegance", "mathematical aesthetics", "code as math", "algorithmic beauty", "mathematical purity", "elegant solution", "mathematical harmony", "code poetry". Make sure to use this skill whenever the user wants code that\'s not just correct but beautiful, demonstrating mathematical insight and elegance.',
    
    "minimalist-zen": 'Writes code that追求 extreme simplicity, minimalism, and zen-like clarity. Use this skill when the user wants code that\'s minimal, clean, and stripped to its essence. Triggers on requests for "minimalist code", "zen programming", "simple code", "clean code", "minimal design", "less is more", "essential code", "code meditation", "simple beauty", "minimalist aesthetic", "zen clarity", "code simplicity". Make sure to use this skill whenever the user wants code that\'s stripped of all unnecessary complexity, achieving maximum impact with minimum means.',
    
    "artistic-creative": 'Writes code as art, emphasizing aesthetics, creativity, and visual beauty. Use this skill when the user wants code that\'s artistic, creative, and visually beautiful. Triggers on requests for "code as art", "artistic programming", "creative coding", "visual programming", "code aesthetics", "beautiful code", "artistic code", "creative algorithms", "generative art", "code visualization", "artistic algorithms", "code poetry", "visual algorithms". Make sure to use this skill whenever the user wants code that transcends functionality to become art, creating visual beauty through algorithms.',
    
    "quantum-computing": 'Write code that mimics quantum computing concepts: superposition, entanglement, quantum gates, and probabilistic outcomes. Use this skill when the user mentions quantum computing, qubits, superposition, entanglement, quantum algorithms, or wants code that embodies quantum principles. Make sure to use this skill whenever the user mentions quantum mechanics, wave functions, Schrodinger\'s cat, quantum teleportation, or any quantum-inspired programming patterns.',
    
    "esoteric-programming": 'Write code in esoteric languages like Brainfuck, Malbolge, Befunge, and other mind-bending languages. Use this skill when the user mentions esoteric programming, code golf, obfuscated code, Brainfuck, or wants to explore unconventional programming paradigms. Make sure to use this skill whenever the user mentions code puzzles, programming languages as art, or wants to challenge conventional programming thinking.',
    
    "biomimicry": 'Write code that mimics biological systems: evolution, neural networks, swarm intelligence, and natural algorithms. Use this skill when the user mentions biomimicry, evolutionary algorithms, neural networks, swarm intelligence, or wants code inspired by nature. Make sure to use this skill whenever the user mentions genetics, ecosystems, flocking behavior, ant colonies, immune systems, or any nature-inspired computing patterns.',
    
    "glitch-art": 'Write code that intentionally creates beautiful glitches, data corruption, and aesthetic errors. Use this skill when the user mentions glitch art, data bending, pixel sorting, datamoshing, or wants code that creates beautiful errors. Make sure to use this skill whenever the user mentions corruption, artifacts, visual noise, digital decay, or any aesthetic of failure and malfunction.',
    
    "steampunk": 'Write code with Victorian-era aesthetics, brass-punk elements, and mechanical computation themes. Use this skill when the user mentions steampunk, Victorian computing, brass mechanics, clockwork, or wants code with industrial revolution aesthetics. Make sure to use this skill whenever the user mentions gears, cogs, steam power, brass, copper, or any aesthetic of retro-futuristic technology.',
    
    "cosmic-horror": 'Write code inspired by Lovecraftian themes, existential dread, and cosmic uncertainty. Use this skill when the user mentions cosmic horror, Lovecraftian themes, existential dread, or wants code that embodies cosmic uncertainty. Make sure to use this skill whenever the user mentions Cthulhu, Eldritch horrors, forbidden knowledge, sanity mechanics, or any aesthetic of cosmic terror and the unknowable.',
    
    "renaissance": 'Write code inspired by Leonardo da Vinci\'s notebooks, mathematical beauty, and humanist ideals. Use this skill when the user mentions renaissance, da Vinci, mathematical beauty, or wants code that embodies humanist ideals and classical aesthetics. Make sure to use this skill whenever the user mentions golden ratio, Vitruvian man, perspective drawing, or any aesthetic of classical art and science.',
    
    "zen-calligraphy": 'Write code as calligraphy, with brush strokes, ink flow, and meditative simplicity. Use this skill when the user mentions zen calligraphy, brush strokes, ink art, or wants code that embodies meditative simplicity and Eastern aesthetics. Make sure to use this skill whenever the user mentions Zen Buddhism, meditation, ink painting, sumi-e, or any aesthetic of minimalist Eastern art.'
}

def update_skill_description(skill_name, new_description):
    """Update the description in a SKILL.md file"""
    skill_path = f"{skill_name}/SKILL.md"
    
    if not os.path.exists(skill_path):
        print(f"Warning: {skill_path} not found")
        return False
    
    with open(skill_path, 'r') as f:
        content = f.read()
    
    # Replace the description in the frontmatter
    # Pattern: description: >- or description: "
    pattern = r'(description:\s*>-\s*\n\s*)(.*?)(\n---|\ndescription:\s*")'
    
    # Simple approach: replace everything between "description:" and the next "---" or new field
    lines = content.split('\n')
    new_lines = []
    in_description = False
    description_started = False
    
    for line in lines:
        if line.startswith('description:'):
            in_description = True
            new_lines.append(f'description: >-')
            new_lines.append(f'  {new_description}')
            continue
        
        if in_description:
            if line.startswith('---') or (not line.startswith(' ') and not line.startswith('\t') and line.strip()):
                in_description = False
                new_lines.append(line)
            # Skip old description lines
            continue
        
        new_lines.append(line)
    
    with open(skill_path, 'w') as f:
        f.write('\n'.join(new_lines))
    
    return True

def main():
    """Update all skill descriptions"""
    print("Updating skill descriptions for better triggering...")
    print()
    
    for skill_name, description in optimized_descriptions.items():
        print(f"Updating {skill_name}...")
        if update_skill_description(skill_name, description):
            print(f"  Updated: {skill_name}")
        else:
            print(f"  Skipped: {skill_name} (file not found)")
    
    print()
    print("All skill descriptions updated!")
    print("The descriptions are now more 'pushy' and specific to improve triggering accuracy.")

if __name__ == "__main__":
    main()
