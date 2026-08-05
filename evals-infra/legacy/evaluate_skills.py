#!/usr/bin/env python3
"""
Simplified skill evaluation script for terry-davis and psych skills
"""

import json
import os
import subprocess
import time
from pathlib import Path

def load_evals(skill_name):
    """Load evaluation test cases"""
    # Get the directory where this script is located
    script_dir = Path(__file__).parent.absolute()
    evals_path = script_dir / skill_name / "evals" / "evals.json"
    
    with open(evals_path, 'r') as f:
        return json.load(f)

def run_skill_on_prompt(skill_name, prompt, output_dir):
    """Run skill on a prompt and save output"""
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # For now, we'll just save the prompt and note that we need to run it
    # In a real evaluation, this would spawn a subagent with the skill loaded
    
    eval_metadata = {
        "skill_name": skill_name,
        "prompt": prompt,
        "timestamp": time.time(),
        "status": "pending"
    }
    
    with open(os.path.join(output_dir, "eval_metadata.json"), 'w') as f:
        json.dump(eval_metadata, f, indent=2)
    
    return eval_metadata

def create_benchmark_report(skill_name, results):
    """Create a simple benchmark report"""
    script_dir = Path(__file__).parent.absolute()
    workspace_dir = script_dir / f"{skill_name}-workspace"
    workspace_dir.mkdir(exist_ok=True)
    
    report = {
        "skill_name": skill_name,
        "total_evals": len(results),
        "completed_evals": sum(1 for r in results if r.get("status") == "completed"),
        "results": results
    }
    
    report_path = workspace_dir / "benchmark.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    return str(report_path)

def main():
    print("Skill Evaluation Script")
    print("=" * 50)
    
    # Get script directory
    script_dir = Path(__file__).parent.absolute()
    
    # Evaluate terry-davis skill
    print("\n1. Evaluating terry-davis skill")
    terry_evals = load_evals("terry-davis")
    terry_results = []
    
    for eval_case in terry_evals["evals"]:
        print(f"\n  Test {eval_case['id']}: {eval_case['prompt'][:50]}...")
        output_dir = script_dir / "terry-davis-workspace" / "iteration-1" / f"eval-{eval_case['id']}" / "with_skill" / "outputs"
        result = run_skill_on_prompt("terry-davis", eval_case['prompt'], str(output_dir))
        terry_results.append(result)
        print(f"    Status: {result['status']}")
    
    # Create benchmark for terry-davis
    terry_report_path = create_benchmark_report("terry-davis", terry_results)
    print(f"\n  Benchmark report saved to: {terry_report_path}")
    
    # Evaluate psych skill
    print("\n2. Evaluating psych skill")
    psych_evals = load_evals("psych")
    psych_results = []
    
    for eval_case in psych_evals["evals"]:
        print(f"\n  Test {eval_case['id']}: {eval_case['prompt'][:50]}...")
        output_dir = script_dir / "psych-workspace" / "iteration-1" / f"eval-{eval_case['id']}" / "with_skill" / "outputs"
        result = run_skill_on_prompt("psych", eval_case['prompt'], str(output_dir))
        psych_results.append(result)
        print(f"    Status: {result['status']}")
    
    # Create benchmark for psych
    psych_report_path = create_benchmark_report("psych", psych_results)
    print(f"\n  Benchmark report saved to: {psych_report_path}")
    
    print("\n" + "=" * 50)
    print("Evaluation setup complete!")
    print("\nNext steps:")
    print("1. Run each test prompt with the skill loaded")
    print("2. Save outputs to the workspace directories")
    print("3. Grade the results against assertions")
    print("4. Generate a benchmark report")
    print("5. Review results in the evaluation viewer")

if __name__ == "__main__":
    main()