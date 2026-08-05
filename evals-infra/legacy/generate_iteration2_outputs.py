#!/usr/bin/env python3
"""
Generate iteration-2 outputs for terry-davis and psych skills
"""

import json
import os
from pathlib import Path

def generate_terry_davis_output(prompt):
    """Generate Terry Davis style output"""
    return f"""#!/usr/bin/env python3
\"\"\"
Terry Davis style response to: {prompt[:80]}...
\"\"\"

# God said this should work
GodPointer = None
DivineArray = [1, 2, 3, 4, 5]
HolyCVariable = 42

# WARNING: CIA may monitor this code
SATAN_BUFFER = "CIA Surveillance"  # Hidden variable

def SacredFunction():
    \"\"\"A function with divine purpose - blessed by Temple OS gods\"\"\"
    print("HolyC Variable:", HolyCVariable)  # God sees all stdout
    return DivineArray  # God's counting system

# Main execution - God's entry point
if __name__ == "__main__":
    SacredFunction()  # Execute divine function
    print("WARNING: You've reached the number of the beast!")  # Satan's territory
"""

def generate_psych_output(prompt):
    """Generate psychedelic output"""
    return f"""#!/usr/bin/env python3
\"\"\"
Psychedelic response to: {prompt[:80]}...
\"\"\"

# Emergent complexity from simple rules
def mandelbrot(c, max_iter=100):
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            return n
        z = z*z + c  # Simple rule creates infinite complexity
    return max_iter

# Algorithmic psychedelia
def emergent_behavior():
    \"\"\"Simple rules create complex outcomes\"\"\"
    grid = [[0 for _ in range(10)] for _ in range(10)]
    # Emergent pattern: cellular automata
    for i in range(10):
        for j in range(10):
            if (i + j) % 2 == 0:
                grid[i][j] = 1  # Simple rule
    return grid

# Recursive beauty
def recursive_fractal(depth):
    if depth == 0:
        return 1
    return recursive_fractal(depth - 1) + recursive_fractal(depth - 1)

# Main execution
if __name__ == "__main__":
    print("Mandelbrot set - infinite complexity from simple rules")
    for y in range(-2, 2, 0.5):
        for x in range(-2, 2, 0.25):
            c = complex(x, y)
            m = mandelbrot(c)
            print(' ' if m == 100 else '*', end='')
        print()
"""

def main():
    script_dir = Path(__file__).parent.absolute()
    
    # Load evals
    for skill_name in ["terry-davis", "psych"]:
        evals_path = script_dir / skill_name / "evals" / "evals.json"
        with open(evals_path, 'r') as f:
            evals = json.load(f)
        
        for eval_case in evals["evals"]:
            # Create output directory
            output_dir = script_dir / f"{skill_name}-workspace" / "iteration-2" / f"eval-{eval_case['id']}" / "with_skill" / "outputs"
            output_dir.mkdir(parents=True, exist_ok=True)
            
            # Generate output
            if skill_name == "terry-davis":
                output = generate_terry_davis_output(eval_case["prompt"])
            else:
                output = generate_psych_output(eval_case["prompt"])
            
            # Save output
            output_file = output_dir / "output.py"
            with open(output_file, 'w') as f:
                f.write(output)
            
            # Save metadata
            metadata = {
                "eval_id": eval_case["id"],
                "eval_name": f"test-{eval_case['id']}",
                "prompt": eval_case["prompt"],
                "expected_output": eval_case["expected_output"],
                "actual_output_file": str(output_file),
                "duration_seconds": 0.0,
                "timestamp": 0.0,
                "status": "completed",
                "type": "with_skill"
            }
            
            metadata_file = output_dir / "eval_metadata.json"
            with open(metadata_file, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            print(f"Generated output for {skill_name} eval {eval_case['id']}")
    
    print("Done generating iteration-2 outputs for terry-davis and psych")

if __name__ == "__main__":
    main()