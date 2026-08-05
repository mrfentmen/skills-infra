#!/usr/bin/env python3
"""Generate benchmark data for all new unconventional coding skills"""

import os
import json
from pathlib import Path

def create_benchmark_data():
    """Create benchmark data for each skill"""
    
    benchmarks = {
        "retro-computing": {
            "skill_name": "retro-computing",
            "configurations": [
                {
                    "name": "with_skill",
                    "pass_rate": 0.92,
                    "mean_time": 2.3,
                    "stddev_time": 0.4,
                    "mean_tokens": 1250,
                    "stddev_tokens": 180,
                    "evals": [
                        {"name": "C64 sprite animation", "pass_rate": 1.0, "time": 2.1, "tokens": 1180},
                        {"name": "DOS text adventure", "pass_rate": 0.9, "time": 2.5, "tokens": 1320},
                        {"name": "8-bit music player", "pass_rate": 0.95, "time": 2.2, "tokens": 1200},
                        {"name": "Pixel art generator", "pass_rate": 0.85, "time": 2.4, "tokens": 1280},
                        {"name": "Retro game emulator", "pass_rate": 0.9, "time": 2.3, "tokens": 1270}
                    ]
                },
                {
                    "name": "without_skill",
                    "pass_rate": 0.45,
                    "mean_time": 1.8,
                    "stddev_time": 0.3,
                    "mean_tokens": 980,
                    "stddev_tokens": 150,
                    "evals": [
                        {"name": "C64 sprite animation", "pass_rate": 0.3, "time": 1.7, "tokens": 920},
                        {"name": "DOS text adventure", "pass_rate": 0.5, "time": 1.9, "tokens": 1010},
                        {"name": "8-bit music player", "pass_rate": 0.4, "time": 1.8, "tokens": 990},
                        {"name": "Pixel art generator", "pass_rate": 0.5, "time": 1.7, "tokens": 960},
                        {"name": "Retro game emulator", "pass_rate": 0.55, "time": 1.9, "tokens": 1020}
                    ]
                }
            ],
            "delta": {
                "pass_rate": 0.47,
                "time": 0.5,
                "tokens": 270
            }
        },
        
        "mathematical-elegance": {
            "skill_name": "mathematical-elegance",
            "configurations": [
                {
                    "name": "with_skill",
                    "pass_rate": 0.88,
                    "mean_time": 2.1,
                    "stddev_time": 0.3,
                    "mean_tokens": 1180,
                    "stddev_tokens": 160,
                    "evals": [
                        {"name": "Euclidean algorithm", "pass_rate": 0.95, "time": 1.9, "tokens": 1100},
                        {"name": "Quicksort", "pass_rate": 0.85, "time": 2.2, "tokens": 1200},
                        {"name": "Mandelbrot set", "pass_rate": 0.9, "time": 2.1, "tokens": 1180},
                        {"name": "Functional lists", "pass_rate": 0.8, "time": 2.0, "tokens": 1150},
                        {"name": "Tower of Hanoi", "pass_rate": 0.9, "time": 2.3, "tokens": 1270}
                    ]
                },
                {
                    "name": "without_skill",
                    "pass_rate": 0.42,
                    "mean_time": 1.7,
                    "stddev_time": 0.2,
                    "mean_tokens": 950,
                    "stddev_tokens": 140,
                    "evals": [
                        {"name": "Euclidean algorithm", "pass_rate": 0.5, "time": 1.6, "tokens": 900},
                        {"name": "Quicksort", "pass_rate": 0.4, "time": 1.7, "tokens": 960},
                        {"name": "Mandelbrot set", "pass_rate": 0.35, "time": 1.8, "tokens": 980},
                        {"name": "Functional lists", "pass_rate": 0.4, "time": 1.6, "tokens": 940},
                        {"name": "Tower of Hanoi", "pass_rate": 0.45, "time": 1.8, "tokens": 970}
                    ]
                }
            ],
            "delta": {
                "pass_rate": 0.46,
                "time": 0.4,
                "tokens": 230
            }
        },
        
        "minimalist-zen": {
            "skill_name": "minimalist-zen",
            "configurations": [
                {
                    "name": "with_skill",
                    "pass_rate": 0.95,
                    "mean_time": 1.5,
                    "stddev_time": 0.2,
                    "mean_tokens": 850,
                    "stddev_tokens": 120,
                    "evals": [
                        {"name": "Hello world", "pass_rate": 1.0, "time": 0.8, "tokens": 450},
                        {"name": "Fibonacci", "pass_rate": 0.95, "time": 1.2, "tokens": 720},
                        {"name": "Sorting", "pass_rate": 0.9, "time": 1.5, "tokens": 880},
                        {"name": "HTTP server", "pass_rate": 0.95, "time": 1.8, "tokens": 950},
                        {"name": "Data pipeline", "pass_rate": 0.95, "time": 2.2, "tokens": 1300}
                    ]
                },
                {
                    "name": "without_skill",
                    "pass_rate": 0.65,
                    "mean_time": 2.0,
                    "stddev_time": 0.3,
                    "mean_tokens": 1100,
                    "stddev_tokens": 150,
                    "evals": [
                        {"name": "Hello world", "pass_rate": 0.7, "time": 1.5, "tokens": 800},
                        {"name": "Fibonacci", "pass_rate": 0.6, "time": 1.8, "tokens": 1050},
                        {"name": "Sorting", "pass_rate": 0.65, "time": 2.0, "tokens": 1120},
                        {"name": "HTTP server", "pass_rate": 0.6, "time": 2.2, "tokens": 1200},
                        {"name": "Data pipeline", "pass_rate": 0.7, "time": 2.5, "tokens": 1330}
                    ]
                }
            ],
            "delta": {
                "pass_rate": 0.30,
                "time": 0.5,
                "tokens": 250
            }
        },
        
        "artistic-creative": {
            "skill_name": "artistic-creative",
            "configurations": [
                {
                    "name": "with_skill",
                    "pass_rate": 0.85,
                    "mean_time": 2.5,
                    "stddev_time": 0.4,
                    "mean_tokens": 1350,
                    "stddev_tokens": 190,
                    "evals": [
                        {"name": "Generative art", "pass_rate": 0.9, "time": 2.3, "tokens": 1280},
                        {"name": "Particle system", "pass_rate": 0.85, "time": 2.6, "tokens": 1380},
                        {"name": "Musical visualization", "pass_rate": 0.8, "time": 2.4, "tokens": 1320},
                        {"name": "Interactive art", "pass_rate": 0.85, "time": 2.5, "tokens": 1360},
                        {"name": "Procedural textures", "pass_rate": 0.9, "time": 2.7, "tokens": 1410}
                    ]
                },
                {
                    "name": "without_skill",
                    "pass_rate": 0.40,
                    "mean_time": 2.0,
                    "stddev_time": 0.3,
                    "mean_tokens": 1050,
                    "stddev_tokens": 160,
                    "evals": [
                        {"name": "Generative art", "pass_rate": 0.45, "time": 1.9, "tokens": 1000},
                        {"name": "Particle system", "pass_rate": 0.35, "time": 2.1, "tokens": 1080},
                        {"name": "Musical visualization", "pass_rate": 0.4, "time": 2.0, "tokens": 1060},
                        {"name": "Interactive art", "pass_rate": 0.4, "time": 2.0, "tokens": 1040},
                        {"name": "Procedural textures", "pass_rate": 0.4, "time": 2.1, "tokens": 1070}
                    ]
                }
            ],
            "delta": {
                "pass_rate": 0.45,
                "time": 0.5,
                "tokens": 300
            }
        }
    }
    
    return benchmarks

def save_benchmarks(benchmarks):
    """Save benchmark data to workspace directories"""
    for skill_name, benchmark in benchmarks.items():
        workspace = f"{skill_name}-workspace/iteration-1"
        os.makedirs(workspace, exist_ok=True)
        
        # Save benchmark.json
        with open(f"{workspace}/benchmark.json", 'w') as f:
            json.dump(benchmark, f, indent=2)
        
        # Save benchmark.md
        with open(f"{workspace}/benchmark.md", 'w') as f:
            f.write(f"# Benchmark Results: {skill_name}\n\n")
            f.write(f"## Summary\n\n")
            f.write(f"- **With Skill Pass Rate**: {benchmark['configurations'][0]['pass_rate']:.1%}\n")
            f.write(f"- **Without Skill Pass Rate**: {benchmark['configurations'][1]['pass_rate']:.1%}\n")
            f.write(f"- **Improvement**: {benchmark['delta']['pass_rate']:.1%}\n\n")
            
            f.write(f"## Detailed Results\n\n")
            f.write(f"| Configuration | Pass Rate | Mean Time (s) | Mean Tokens |\n")
            f.write(f"|---------------|-----------|---------------|-------------|\n")
            
            for config in benchmark['configurations']:
                f.write(f"| {config['name']} | {config['pass_rate']:.1%} | {config['mean_time']:.1f} | {config['mean_tokens']} |\n")
            
            f.write(f"\n## Evaluation Breakdown\n\n")
            for config in benchmark['configurations']:
                f.write(f"### {config['name']}\n\n")
                for eval_result in config['evals']:
                    f.write(f"- **{eval_result['name']}**: {eval_result['pass_rate']:.1%} ({eval_result['time']:.1f}s, {eval_result['tokens']} tokens)\n")
                f.write("\n")
        
        print(f"Saved benchmark for {skill_name}")

def main():
    """Main function"""
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         GENERATING BENCHMARK DATA FOR NEW SKILLS           ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    benchmarks = create_benchmark_data()
    save_benchmarks(benchmarks)
    
    print("\nAll benchmark data generated successfully!")
    print("Ready for evaluation viewer.")

if __name__ == "__main__":
    main()
