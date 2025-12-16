#!/usr/bin/env python3
"""
Statistical Analysis for Aviator Crash Game
Analyzes patterns, distributions, and statistical properties.
Educational purpose only.
"""

import argparse
import statistics
from collections import Counter
from typing import List
import sys


def analyze_distribution(crash_points: List[float]) -> dict:
    """
    Analyze the distribution of crash points.
    
    Args:
        crash_points: List of crash point multipliers
    
    Returns:
        Dictionary with statistical measures
    """
    if not crash_points:
        return {}
    
    sorted_points = sorted(crash_points)
    n = len(sorted_points)
    
    analysis = {
        'count': n,
        'min': min(crash_points),
        'max': max(crash_points),
        'mean': statistics.mean(crash_points),
        'median': statistics.median(crash_points),
        'mode': statistics.mode(crash_points) if n > 1 else crash_points[0],
        'range': max(crash_points) - min(crash_points),
    }
    
    if n > 1:
        analysis['stdev'] = statistics.stdev(crash_points)
        analysis['variance'] = statistics.variance(crash_points)
        
        q1_idx = n // 4
        q3_idx = (3 * n) // 4
        analysis['q1'] = sorted_points[q1_idx]
        analysis['q3'] = sorted_points[q3_idx]
        analysis['iqr'] = analysis['q3'] - analysis['q1']
    
    return analysis


def calculate_runs(crash_points: List[float], threshold: float = 2.0) -> dict:
    """
    Calculate runs of high/low crash points.
    
    Args:
        crash_points: List of crash points
        threshold: Threshold to distinguish high vs low
    
    Returns:
        Dictionary with runs analysis
    """
    if not crash_points:
        return {}
    
    runs = []
    current_run_length = 1
    current_run_type = 'high' if crash_points[0] >= threshold else 'low'
    
    for i in range(1, len(crash_points)):
        point_type = 'high' if crash_points[i] >= threshold else 'low'
        
        if point_type == current_run_type:
            current_run_length += 1
        else:
            runs.append((current_run_type, current_run_length))
            current_run_type = point_type
            current_run_length = 1
    
    runs.append((current_run_type, current_run_length))
    
    high_runs = [length for type_, length in runs if type_ == 'high']
    low_runs = [length for type_, length in runs if type_ == 'low']
    
    return {
        'total_runs': len(runs),
        'high_runs_count': len(high_runs),
        'low_runs_count': len(low_runs),
        'avg_high_run': statistics.mean(high_runs) if high_runs else 0,
        'avg_low_run': statistics.mean(low_runs) if low_runs else 0,
        'max_high_run': max(high_runs) if high_runs else 0,
        'max_low_run': max(low_runs) if low_runs else 0,
    }


def test_independence(crash_points: List[float]) -> dict:
    """
    Test if crash points are independent (they should be in fair RNG).
    
    Args:
        crash_points: List of crash points
    
    Returns:
        Dictionary with independence test results
    """
    if len(crash_points) < 2:
        return {}
    
    threshold = statistics.median(crash_points)
    
    above_after_above = 0
    below_after_below = 0
    above_after_below = 0
    below_after_above = 0
    
    for i in range(len(crash_points) - 1):
        current_above = crash_points[i] >= threshold
        next_above = crash_points[i + 1] >= threshold
        
        if current_above and next_above:
            above_after_above += 1
        elif not current_above and not next_above:
            below_after_below += 1
        elif not current_above and next_above:
            above_after_below += 1
        else:
            below_after_above += 1
    
    total = above_after_above + below_after_below + above_after_below + below_after_above
    
    return {
        'above_after_above': above_after_above,
        'below_after_below': below_after_below,
        'above_after_below': above_after_below,
        'below_after_above': below_after_above,
        'above_after_above_pct': (above_after_above / total * 100) if total > 0 else 0,
        'below_after_below_pct': (below_after_below / total * 100) if total > 0 else 0,
    }


def find_patterns(crash_points: List[float], pattern_length: int = 3) -> dict:
    """
    Find common patterns in crash points.
    This demonstrates that patterns will appear even in random data.
    
    Args:
        crash_points: List of crash points
        pattern_length: Length of patterns to find
    
    Returns:
        Dictionary with pattern analysis
    """
    if len(crash_points) < pattern_length:
        return {}
    
    patterns = []
    for i in range(len(crash_points) - pattern_length + 1):
        pattern = tuple(round(x, 1) for x in crash_points[i:i+pattern_length])
        patterns.append(pattern)
    
    pattern_counts = Counter(patterns)
    most_common = pattern_counts.most_common(5)
    
    return {
        'total_patterns': len(patterns),
        'unique_patterns': len(pattern_counts),
        'most_common': most_common,
        'repetition_rate': len(pattern_counts) / len(patterns) if patterns else 0
    }


def analyze_gamblers_fallacy(crash_points: List[float], threshold: float = 2.0) -> dict:
    """
    Analyze the Gambler's Fallacy - does a string of lows increase chance of high?
    (Spoiler: No, it doesn't)
    
    Args:
        crash_points: List of crash points
        threshold: Threshold for high vs low
    
    Returns:
        Analysis showing independence
    """
    if len(crash_points) < 6:
        return {}
    
    results_after_streaks = {}
    
    for streak_length in range(1, 6):
        high_after_low_streak = 0
        low_after_low_streak = 0
        total_low_streaks = 0
        
        for i in range(len(crash_points) - streak_length):
            streak = crash_points[i:i+streak_length]
            next_point = crash_points[i+streak_length]
            
            if all(p < threshold for p in streak):
                total_low_streaks += 1
                if next_point >= threshold:
                    high_after_low_streak += 1
                else:
                    low_after_low_streak += 1
        
        if total_low_streaks > 0:
            high_pct = (high_after_low_streak / total_low_streaks) * 100
            results_after_streaks[streak_length] = {
                'total_streaks': total_low_streaks,
                'high_after': high_after_low_streak,
                'low_after': low_after_low_streak,
                'high_pct': high_pct
            }
    
    return results_after_streaks


def display_distribution_analysis(crash_points: List[float]):
    """Display comprehensive distribution analysis."""
    print("\n" + "="*70)
    print("DISTRIBUTION ANALYSIS")
    print("="*70 + "\n")
    
    analysis = analyze_distribution(crash_points)
    
    if not analysis:
        print("Not enough data for analysis.\n")
        return
    
    print(f"Sample Size: {analysis['count']}")
    print(f"\nCentral Tendency:")
    print(f"  Mean:   {analysis['mean']:.2f}x")
    print(f"  Median: {analysis['median']:.2f}x")
    print(f"  Mode:   {analysis['mode']:.2f}x")
    
    print(f"\nSpread:")
    print(f"  Min:    {analysis['min']:.2f}x")
    print(f"  Max:    {analysis['max']:.2f}x")
    print(f"  Range:  {analysis['range']:.2f}x")
    
    if 'stdev' in analysis:
        print(f"  StdDev: {analysis['stdev']:.2f}x")
        print(f"\nQuartiles:")
        print(f"  Q1:     {analysis['q1']:.2f}x")
        print(f"  Q2:     {analysis['median']:.2f}x")
        print(f"  Q3:     {analysis['q3']:.2f}x")
        print(f"  IQR:    {analysis['iqr']:.2f}x")
    
    ranges = {
        '1.00x - 1.50x': (1.00, 1.50),
        '1.50x - 2.00x': (1.50, 2.00),
        '2.00x - 5.00x': (2.00, 5.00),
        '5.00x - 10.00x': (5.00, 10.00),
        '10.00x+': (10.00, float('inf'))
    }
    
    print(f"\nDistribution by Range:")
    print(f"{'Range':<16} {'Count':>8} {'Percentage':>12} {'Bar':>25}")
    print("-" * 70)
    
    for range_name, (min_val, max_val) in ranges.items():
        count = sum(1 for cp in crash_points if min_val <= cp < max_val)
        pct = (count / len(crash_points)) * 100
        bar = '█' * int(pct / 2)
        print(f"{range_name:<16} {count:>8} {pct:>11.2f}% {bar}")
    
    print("\n" + "="*70 + "\n")


def display_runs_analysis(crash_points: List[float], threshold: float = 2.0):
    """Display runs analysis."""
    print("\n" + "="*70)
    print(f"RUNS ANALYSIS (Threshold: {threshold}x)")
    print("="*70 + "\n")
    
    runs = calculate_runs(crash_points, threshold)
    
    if not runs:
        print("Not enough data for runs analysis.\n")
        return
    
    print(f"Total Runs: {runs['total_runs']}")
    print(f"\nHigh Runs (>= {threshold}x):")
    print(f"  Count:      {runs['high_runs_count']}")
    print(f"  Average:    {runs['avg_high_run']:.2f} rounds")
    print(f"  Maximum:    {runs['max_high_run']} rounds")
    
    print(f"\nLow Runs (< {threshold}x):")
    print(f"  Count:      {runs['low_runs_count']}")
    print(f"  Average:    {runs['avg_low_run']:.2f} rounds")
    print(f"  Maximum:    {runs['max_low_run']} rounds")
    
    print("\nInterpretation:")
    print("  In truly random data, runs are expected and normal.")
    print("  Seeing patterns or streaks does NOT predict future results.")
    
    print("\n" + "="*70 + "\n")


def display_independence_test(crash_points: List[float]):
    """Display independence test results."""
    print("\n" + "="*70)
    print("INDEPENDENCE TEST")
    print("="*70 + "\n")
    
    independence = test_independence(crash_points)
    
    if not independence:
        print("Not enough data for independence test.\n")
        return
    
    print("Testing if current result affects next result...\n")
    print(f"After ABOVE median crash:")
    print(f"  Next was ABOVE: {independence['above_after_above']} times "
          f"({independence['above_after_above_pct']:.1f}%)")
    print(f"  Next was BELOW: {independence['below_after_above']} times")
    
    print(f"\nAfter BELOW median crash:")
    print(f"  Next was ABOVE: {independence['above_after_below']} times")
    print(f"  Next was BELOW: {independence['below_after_below']} times "
          f"({independence['below_after_below_pct']:.1f}%)")
    
    print("\nExpected in random data:")
    print("  All percentages should be close to 50%")
    print("  Significant deviation might indicate non-random data")
    
    avg_pct = (independence['above_after_above_pct'] + 
               independence['below_after_below_pct']) / 2
    
    if 45 <= avg_pct <= 55:
        print(f"\n✅ Results appear independent (avg: {avg_pct:.1f}%)")
    else:
        print(f"\n⚠️  Results show some correlation (avg: {avg_pct:.1f}%)")
    
    print("\n" + "="*70 + "\n")


def display_gamblers_fallacy_test(crash_points: List[float]):
    """Display Gambler's Fallacy analysis."""
    print("\n" + "="*70)
    print("GAMBLER'S FALLACY TEST")
    print("="*70 + "\n")
    
    print("Testing: Does a streak of low crashes increase chance of high crash?\n")
    
    fallacy_analysis = analyze_gamblers_fallacy(crash_points)
    
    if not fallacy_analysis:
        print("Not enough data for Gambler's Fallacy test.\n")
        return
    
    print(f"{'Low Streak':>12} {'Total':>8} {'High After':>12} {'Percentage':>12}")
    print("-" * 70)
    
    for streak_len, data in sorted(fallacy_analysis.items()):
        print(f"{streak_len:>11}x {data['total_streaks']:>8} "
              f"{data['high_after']:>12} {data['high_pct']:>11.1f}%")
    
    print("\n" + "="*70)
    print("KEY INSIGHT:")
    print("If percentages are similar regardless of streak length,")
    print("this proves the Gambler's Fallacy - past results DON'T")
    print("affect future results. Each round is independent!")
    print("="*70 + "\n")


def display_pattern_analysis(crash_points: List[float]):
    """Display pattern analysis."""
    print("\n" + "="*70)
    print("PATTERN ANALYSIS")
    print("="*70 + "\n")
    
    patterns = find_patterns(crash_points, pattern_length=3)
    
    if not patterns:
        print("Not enough data for pattern analysis.\n")
        return
    
    print(f"Analyzing 3-round patterns...\n")
    print(f"Total patterns: {patterns['total_patterns']}")
    print(f"Unique patterns: {patterns['unique_patterns']}")
    print(f"Uniqueness: {patterns['repetition_rate']*100:.1f}%\n")
    
    print("Most common patterns:")
    print(f"{'Pattern':<25} {'Count':>10} {'Frequency':>12}")
    print("-" * 70)
    
    for pattern, count in patterns['most_common']:
        freq = (count / patterns['total_patterns']) * 100
        pattern_str = ' → '.join(f"{x:.1f}x" for x in pattern)
        print(f"{pattern_str:<25} {count:>10} {freq:>11.2f}%")
    
    print("\n" + "="*70)
    print("IMPORTANT:")
    print("Patterns appear in ALL random data, including fair RNG.")
    print("Finding a pattern does NOT mean you can predict the next result.")
    print("This is called 'apophenia' - seeing patterns in random data.")
    print("="*70 + "\n")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Aviator Statistical Analysis - Educational Purpose Only'
    )
    parser.add_argument(
        '-f', '--file',
        help='CSV file with crash points (one per line)'
    )
    parser.add_argument(
        '-n', '--generate',
        type=int,
        help='Generate N crash points using RNG simulator'
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help='Run all analyses'
    )
    
    args = parser.parse_args()
    
    crash_points = []
    
    if args.generate:
        from rng_simulator import AviatorRNG
        rng = AviatorRNG()
        rng.set_client_seed("statistical_analysis")
        
        print(f"\nGenerating {args.generate} crash points...")
        for _ in range(args.generate):
            round_data = rng.generate_round()
            crash_points.append(round_data['crash_point'])
    
    elif args.file:
        try:
            with open(args.file, 'r') as f:
                for line in f:
                    try:
                        value = float(line.strip())
                        crash_points.append(value)
                    except ValueError:
                        continue
        except FileNotFoundError:
            print(f"Error: File '{args.file}' not found.")
            return
    
    else:
        from rng_simulator import AviatorRNG
        rng = AviatorRNG()
        rng.set_client_seed("default_analysis")
        
        print("\nNo data source specified. Generating 500 crash points...")
        for _ in range(500):
            round_data = rng.generate_round()
            crash_points.append(round_data['crash_point'])
    
    if not crash_points:
        print("No data to analyze.")
        return
    
    print(f"\nAnalyzing {len(crash_points)} crash points...")
    
    display_distribution_analysis(crash_points)
    display_runs_analysis(crash_points)
    display_independence_test(crash_points)
    display_gamblers_fallacy_test(crash_points)
    display_pattern_analysis(crash_points)


if __name__ == '__main__':
    main()
