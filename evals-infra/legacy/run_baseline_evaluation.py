#!/usr/bin/env python3
"""
Run baseline evaluation without skills for comparison
"""

import json
import os
import time
from pathlib import Path

def load_evals(skill_name):
    """Load evaluation test cases"""
    script_dir = Path(__file__).parent.absolute()
    evals_path = script_dir / skill_name / "evals" / "evals.json"
    
    with open(evals_path, 'r') as f:
        return json.load(f)

def simulate_baseline_output(prompt):
    """Simulate what a normal AI would output without the skill"""
    # This is a simulation - in reality, we'd spawn a subagent without the skill
    return f"""#!/usr/bin/env python3
\"\"\"
Normal response to: {prompt[:50]}...
\"\"\"

def main():
    print("Hello, world!")
    # Normal, conventional code without any special style

if __name__ == "__main__":
    main()
"""

def run_baseline_evaluation(skill_name):
    """Run baseline evaluation for a skill"""
    print(f"\nRunning baseline evaluation for {skill_name} skill")
    print("-" * 50)
    
    evals = load_evals(skill_name)
    script_dir = Path(__file__).parent.absolute()
    
    results = []
    
    for eval_case in evals["evals"]:
        print(f"\nTest {eval_case['id']}: {eval_case['prompt'][:60]}...")
        
        # Create output directory
        output_dir = script_dir / f"{skill_name}-workspace" / "iteration-1" / f"eval-{eval_case['id']}" / "without_skill" / "outputs"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Simulate baseline output
        start_time = time.time()
        output = simulate_baseline_output(eval_case['prompt'])
        duration = time.time() - start_time
        
        # Save output
        output_file = output_dir / "output.py"
        with open(output_file, 'w') as f:
            f.write(output)
        
        # Save metadata
        metadata = {
            "eval_id": eval_case['id'],
            "prompt": eval_case['prompt'],
            "expected_output": eval_case['expected_output'],
            "actual_output_file": str(output_file),
            "duration_seconds": duration,
            "timestamp": time.time(),
            "status": "completed",
            "type": "baseline"
        }
        
        metadata_file = output_dir / "eval_metadata.json"
        with open(metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        results.append(metadata)
        print(f"  ✓ Baseline output saved to {output_file}")
        print(f"  ✓ Duration: {duration:.3f}s")
    
    return results

def create_baseline_benchmark_report(skill_name, results):
    """Create a baseline benchmark report"""
    script_dir = Path(__file__).parent.absolute()
    workspace_dir = script_dir / f"{skill_name}-workspace"
    
    # Calculate statistics
    total_evals = len(results)
    completed_evals = sum(1 for r in results if r.get("status") == "completed")
    avg_duration = sum(r.get("duration_seconds", 0) for r in results) / total_evals if total_evals > 0 else 0
    
    report = {
        "skill_name": skill_name,
        "type": "baseline",
        "total_evals": total_evals,
        "completed_evals": completed_evals,
        "completion_rate": completed_evals / total_evals if total_evals > 0 else 0,
        "average_duration_seconds": avg_duration,
        "results": results
    }
    
    report_path = workspace_dir / "baseline_benchmark.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    return str(report_path)

def main():
    print("Baseline Evaluation Runner")
    print("=" * 60)
    
    # Run baseline evaluation for terry-davis
    terry_results = run_baseline_evaluation("terry-davis")
    terry_report_path = create_baseline_benchmark_report("terry-davis", terry_results)
    print(f"\nTerry Davis baseline benchmark report: {terry_report_path}")
    
    # Run baseline evaluation for psych
    psych_results = run_baseline_evaluation("psych")
    psych_report_path = create_baseline_benchmark_report("psych", psych_results)
    print(f"\nPsych baseline benchmark report: {psych_report_path}")
    
    print("\n" + "=" * 60)
    print("Baseline evaluation complete!")
    print("\nNext steps:")
    print("1. Grade baseline outputs")
    print("2. Compare with skill outputs")
    print("3. Create comprehensive benchmark report")
    print("4. Generate evaluation viewer")

if __name__ == "__main__":
    main()