#!/usr/bin/env python3
"""
Grade baseline outputs and compare with skill outputs
"""

import json
import os
from pathlib import Path

def load_benchmark_report(skill_name, report_type="benchmark"):
    """Load benchmark report"""
    script_dir = Path(__file__).parent.absolute()
    if report_type == "baseline":
        report_path = script_dir / f"{skill_name}-workspace" / "baseline_benchmark.json"
    else:
        report_path = script_dir / f"{skill_name}-workspace" / "benchmark.json"
    
    with open(report_path, 'r') as f:
        return json.load(f)

def grade_terry_davis_output(output_file):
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

def grade_psych_output(output_file):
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

def grade_skill_outputs(skill_name, report_type):
    """Grade all outputs for a skill"""
    print(f"\nGrading {skill_name} skill outputs ({report_type})")
    print("-" * 50)
    
    benchmark = load_benchmark_report(skill_name, report_type)
    script_dir = Path(__file__).parent.absolute()
    
    grades = []
    
    for result in benchmark["results"]:
        eval_id = result["eval_id"]
        
        if report_type == "baseline":
            output_file = script_dir / f"{skill_name}-workspace" / "iteration-1" / f"eval-{eval_id}" / "without_skill" / "outputs" / "output.py"
        else:
            output_file = script_dir / f"{skill_name}-workspace" / "iteration-1" / f"eval-{eval_id}" / "with_skill" / "outputs" / "output.py"
        
        if output_file.exists():
            if skill_name == "terry-davis":
                grade = grade_terry_davis_output(str(output_file))
            else:
                grade = grade_psych_output(str(output_file))
            
            grades.append({
                "eval_id": eval_id,
                "prompt": result["prompt"][:60] + "...",
                "grade": grade,
                "type": report_type
            })
            
            print(f"\nTest {eval_id}: {result['prompt'][:50]}...")
            print(f"  Score: {grade['score']:.2f} ({grade['passed']}/{grade['total']} criteria)")
            print(f"  Grade: {grade['grade']}")
            
            # Show which criteria passed
            for criterion, passed in grade["criteria"].items():
                status = "✓" if passed else "✗"
                print(f"    {status} {criterion}")
    
    return grades

def create_comparison_report(skill_name, with_skill_grades, baseline_grades):
    """Create a comparison report"""
    script_dir = Path(__file__).parent.absolute()
    workspace_dir = script_dir / f"{skill_name}-workspace"
    
    # Calculate statistics
    with_skill_scores = [g["grade"]["score"] for g in with_skill_grades]
    baseline_scores = [g["grade"]["score"] for g in baseline_grades]
    
    avg_with_skill = sum(with_skill_scores) / len(with_skill_scores) if with_skill_scores else 0
    avg_baseline = sum(baseline_scores) / len(baseline_scores) if baseline_scores else 0
    
    # Count grade distributions
    with_skill_dist = {}
    baseline_dist = {}
    
    for g in with_skill_grades:
        grade = g["grade"]["grade"]
        with_skill_dist[grade] = with_skill_dist.get(grade, 0) + 1
    
    for g in baseline_grades:
        grade = g["grade"]["grade"]
        baseline_dist[grade] = baseline_dist.get(grade, 0) + 1
    
    report = {
        "skill_name": skill_name,
        "comparison": {
            "with_skill": {
                "average_score": avg_with_skill,
                "grade_distribution": with_skill_dist,
                "total_graded": len(with_skill_grades)
            },
            "baseline": {
                "average_score": avg_baseline,
                "grade_distribution": baseline_dist,
                "total_graded": len(baseline_grades)
            },
            "improvement": avg_with_skill - avg_baseline,
            "improvement_percentage": ((avg_with_skill - avg_baseline) / avg_baseline * 100) if avg_baseline > 0 else 0
        },
        "with_skill_grades": with_skill_grades,
        "baseline_grades": baseline_grades
    }
    
    report_path = workspace_dir / "comparison_report.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    return str(report_path)

def main():
    print("Skill Grading and Comparison Script")
    print("=" * 60)
    
    # Grade terry-davis skill outputs
    terry_with_skill_grades = grade_skill_outputs("terry-davis", "benchmark")
    terry_baseline_grades = grade_skill_outputs("terry-davis", "baseline")
    terry_report_path = create_comparison_report("terry-davis", terry_with_skill_grades, terry_baseline_grades)
    print(f"\nTerry Davis comparison report: {terry_report_path}")
    
    # Grade psych skill outputs
    psych_with_skill_grades = grade_skill_outputs("psych", "benchmark")
    psych_baseline_grades = grade_skill_outputs("psych", "baseline")
    psych_report_path = create_comparison_report("psych", psych_with_skill_grades, psych_baseline_grades)
    print(f"\nPsych comparison report: {psych_report_path}")
    
    print("\n" + "=" * 60)
    print("Grading and comparison complete!")
    print("\nSummary:")
    print(f"  Terry Davis improvement: {((sum(g['grade']['score'] for g in terry_with_skill_grades) / len(terry_with_skill_grades)) - (sum(g['grade']['score'] for g in terry_baseline_grades) / len(terry_baseline_grades))) * 100:.1f}%")
    print(f"  Psych improvement: {((sum(g['grade']['score'] for g in psych_with_skill_grades) / len(psych_with_skill_grades)) - (sum(g['grade']['score'] for g in psych_baseline_grades) / len(psych_baseline_grades))) * 100:.1f}%")

if __name__ == "__main__":
    main()