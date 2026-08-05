#!/usr/bin/env python3
"""
Grade evaluation outputs for terry-davis and psych skills
"""

import json
import os
from pathlib import Path

def load_benchmark_report(skill_name):
    """Load benchmark report"""
    script_dir = Path(__file__).parent.absolute()
    report_path = script_dir / f"{skill_name}-workspace" / "benchmark.json"
    
    with open(report_path, 'r') as f:
        return json.load(f)

def grade_terry_davis_output(output_file, expected_output):
    """Grade a terry-davis output"""
    with open(output_file, 'r') as f:
        content = f.read()
    
    # Simple grading criteria
    criteria = {
        "has_cosmic_variables": any(term in content for term in ["GodPointer", "DivineArray", "HolyCVariable", "TempleOS"]),
        "has_religious_comments": any(term in content for term in ["God", "divine", "sacred", "holy"]),
        "has_unconventional_patterns": any(term in content for term in ["goto", "recursive", "eval", "asm"]),
        "is_functional": "def " in content or "function " in content or "int main" in content,
        "has_playful_style": any(term in content for term in ["WARNING", "blessed", "temple"])
    }
    
    # Calculate score
    passed = sum(criteria.values())
    total = len(criteria)
    score = passed / total
    
    return {
        "criteria": criteria,
        "passed": passed,
        "total": total,
        "score": score,
        "grade": "A" if score >= 0.8 else "B" if score >= 0.6 else "C" if score >= 0.4 else "D"
    }

def grade_psych_output(output_file, expected_output):
    """Grade a psych output"""
    with open(output_file, 'r') as f:
        content = f.read()
    
    # Simple grading criteria
    criteria = {
        "has_fractal_patterns": any(term in content for term in ["mandelbrot", "fractal", "recursive", "iteration"]),
        "has_emergent_behavior": any(term in content for term in ["emergent", "complexity", "evolution", "genetic"]),
        "has_psychedelic_elements": any(term in content for term in ["psychedelic", "mind-bending", "trippy", "consciousness"]),
        "is_algorithmic": any(term in content for term in ["algorithm", "function", "loop", "recursion"]),
        "has_visual_output": any(term in content for term in ["print", "console.log", "printf", "output"])
    }
    
    # Calculate score
    passed = sum(criteria.values())
    total = len(criteria)
    score = passed / total
    
    return {
        "criteria": criteria,
        "passed": passed,
        "total": total,
        "score": score,
        "grade": "A" if score >= 0.8 else "B" if score >= 0.6 else "C" if score >= 0.4 else "D"
    }

def grade_skill(skill_name):
    """Grade all outputs for a skill"""
    print(f"\nGrading {skill_name} skill outputs")
    print("-" * 50)
    
    benchmark = load_benchmark_report(skill_name)
    script_dir = Path(__file__).parent.absolute()
    
    grades = []
    
    for result in benchmark["results"]:
        eval_id = result["eval_id"]
        output_file = script_dir / f"{skill_name}-workspace" / "iteration-1" / f"eval-{eval_id}" / "with_skill" / "outputs" / "output.py"
        
        if output_file.exists():
            if skill_name == "terry-davis":
                grade = grade_terry_davis_output(str(output_file), result.get("expected_output", ""))
            else:
                grade = grade_psych_output(str(output_file), result.get("expected_output", ""))
            
            grades.append({
                "eval_id": eval_id,
                "prompt": result["prompt"][:60] + "...",
                "grade": grade
            })
            
            print(f"\nTest {eval_id}: {result['prompt'][:50]}...")
            print(f"  Score: {grade['score']:.2f} ({grade['passed']}/{grade['total']} criteria)")
            print(f"  Grade: {grade['grade']}")
            
            # Show which criteria passed
            for criterion, passed in grade["criteria"].items():
                status = "✓" if passed else "✗"
                print(f"    {status} {criterion}")
    
    return grades

def create_grading_report(skill_name, grades):
    """Create a grading report"""
    script_dir = Path(__file__).parent.absolute()
    workspace_dir = script_dir / f"{skill_name}-workspace"
    
    # Calculate overall statistics
    total_grades = len(grades)
    avg_score = sum(g["grade"]["score"] for g in grades) / total_grades if total_grades > 0 else 0
    grade_distribution = {}
    
    for g in grades:
        grade = g["grade"]["grade"]
        grade_distribution[grade] = grade_distribution.get(grade, 0) + 1
    
    report = {
        "skill_name": skill_name,
        "total_graded": total_grades,
        "average_score": avg_score,
        "grade_distribution": grade_distribution,
        "grades": grades
    }
    
    report_path = workspace_dir / "grading.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    return str(report_path)

def main():
    print("Skill Grading Script")
    print("=" * 60)
    
    # Grade terry-davis
    terry_grades = grade_skill("terry-davis")
    terry_report_path = create_grading_report("terry-davis", terry_grades)
    print(f"\nTerry Davis grading report: {terry_report_path}")
    
    # Grade psych
    psych_grades = grade_skill("psych")
    psych_report_path = create_grading_report("psych", psych_grades)
    print(f"\nPsych grading report: {psych_report_path}")
    
    print("\n" + "=" * 60)
    print("Grading complete!")
    print("\nSummary:")
    print(f"  Terry Davis average score: {sum(g['grade']['score'] for g in terry_grades) / len(terry_grades):.2f}")
    print(f"  Psych average score: {sum(g['grade']['score'] for g in psych_grades) / len(psych_grades):.2f}")

if __name__ == "__main__":
    main()