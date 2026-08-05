#!/usr/bin/env python3
"""
Generate benchmark.json for iteration-2 for all skills
"""

import json
import os
from pathlib import Path

def load_grading_report(skill_name):
    """Load grading report"""
    script_dir = Path(__file__).parent.absolute()
    report_path = script_dir / f"{skill_name}-workspace" / "grading.json"
    
    with open(report_path, 'r') as f:
        return json.load(f)

def load_baseline_results(skill_name):
    """Load baseline results from iteration-1"""
    script_dir = Path(__file__).parent.absolute()
    workspace_dir = script_dir / f"{skill_name}-workspace"
    
    # Try to load iteration-1 benchmark
    iteration1_path = workspace_dir / "benchmark.json"
    if iteration1_path.exists():
        with open(iteration1_path, 'r') as f:
            data = json.load(f)
            # Extract baseline results
            if "baseline_results" in data:
                return data["baseline_results"]
    
    # If no baseline results, create dummy ones
    return []

def create_benchmark_report(skill_name):
    """Create benchmark report for iteration-2"""
    script_dir = Path(__file__).parent.absolute()
    workspace_dir = script_dir / f"{skill_name}-workspace"
    
    # Load grading report
    grading = load_grading_report(skill_name)
    
    # Load baseline results
    baseline_results = load_baseline_results(skill_name)
    
    # Create with_skill results from grading
    with_skill_results = []
    for grade in grading["grades"]:
        with_skill_results.append({
            "eval_id": grade["eval_id"],
            "prompt": grade["prompt"],
            "grade": grade["grade"]
        })
    
    # Calculate statistics
    with_skill_scores = [g["grade"]["score"] for g in with_skill_results]
    baseline_scores = []
    for result in baseline_results:
        if "grade" in result:
            baseline_scores.append(result["grade"]["score"])
    
    avg_with_skill = sum(with_skill_scores) / len(with_skill_scores) if with_skill_scores else 0
    avg_baseline = sum(baseline_scores) / len(baseline_scores) if baseline_scores else 0
    
    # Create report
    report = {
        "skill_name": skill_name,
        "iteration": 2,
        "comparison": {
            "with_skill": {
                "average_score": avg_with_skill,
                "total_graded": len(with_skill_results),
                "grades": with_skill_results
            },
            "baseline": {
                "average_score": avg_baseline,
                "total_graded": len(baseline_scores),
                "grades": baseline_results
            },
            "improvement": avg_with_skill - avg_baseline,
            "improvement_percentage": ((avg_with_skill - avg_baseline) / avg_baseline * 100) if avg_baseline > 0 else 0
        },
        "with_skill_results": with_skill_results,
        "baseline_results": baseline_results
    }
    
    # Save report
    report_path = workspace_dir / "benchmark.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    return str(report_path)

def main():
    print("Generating benchmark.json for iteration-2")
    print("=" * 60)
    
    for skill_name in ["terry-davis", "psych", "no-bullshit", "smoker"]:
        print(f"\nGenerating benchmark for {skill_name}")
        report_path = create_benchmark_report(skill_name)
        print(f"  Saved to: {report_path}")
    
    print("\n" + "=" * 60)
    print("Benchmark generation complete!")

if __name__ == "__main__":
    main()