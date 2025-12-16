#!/usr/bin/env python3
"""
Pattern Analyzer for Aviator (Educational Purpose Only)

This module demonstrates why pattern-based prediction DOES NOT WORK.
It shows that patterns exist in random data but have no predictive value.
"""

import argparse
from collections import deque, defaultdict
from typing import List, Dict
import sys


class PatternAnalyzer:
    """
    Analyzes patterns in crash data to demonstrate they have no predictive value.
    """
    
    def __init__(self, pattern_length: int = 5):
        """
        Initialize pattern analyzer.
        
        Args:
            pattern_length: Length of patterns to track
        """
        self.pattern_length = pattern_length
        self.patterns = defaultdict(list)
        self.history = deque(maxlen=pattern_length)
    
    def categorize_crash(self, crash_point: float) -> str:
        """
        Categorize a crash point into a category.
        
        Args:
            crash_point: The crash multiplier
        
        Returns:
            Category string
        """
        if crash_point < 1.5:
            return 'VL'  # Very Low
        elif crash_point < 2.0:
            return 'L'   # Low
        elif crash_point < 5.0:
            return 'M'   # Medium
        elif crash_point < 10.0:
            return 'H'   # High
        else:
            return 'VH'  # Very High
    
    def add_crash_point(self, crash_point: float):
        """
        Add a crash point to the pattern history.
        
        Args:
            crash_point: The crash multiplier
        """
        if len(self.history) == self.pattern_length:
            pattern = tuple(self.history)
            category = self.categorize_crash(crash_point)
            self.patterns[pattern].append(category)
        
        self.history.append(self.categorize_crash(crash_point))
    
    def analyze_patterns(self) -> Dict:
        """
        Analyze collected patterns.
        
        Returns:
            Dictionary with pattern analysis
        """
        if not self.patterns:
            return {}
        
        pattern_predictions = {}
        total_patterns = len(self.patterns)
        
        for pattern, outcomes in self.patterns.items():
            if len(outcomes) < 2:
                continue
            
            outcome_counts = defaultdict(int)
            for outcome in outcomes:
                outcome_counts[outcome] += 1
            
            most_common = max(outcome_counts.items(), key=lambda x: x[1])
            total_occurrences = len(outcomes)
            
            pattern_predictions[pattern] = {
                'occurrences': total_occurrences,
                'outcomes': dict(outcome_counts),
                'most_common': most_common[0],
                'confidence': (most_common[1] / total_occurrences) * 100
            }
        
        return pattern_predictions
    
    def test_prediction_accuracy(self, test_data: List[float]) -> Dict:
        """
        Test how accurate pattern-based predictions would be.
        This will show they're no better than random guessing.
        
        Args:
            test_data: List of crash points to test predictions on
        
        Returns:
            Dictionary with accuracy results
        """
        pattern_predictions = self.analyze_patterns()
        
        if not pattern_predictions:
            return {'error': 'No patterns to test'}
        
        correct_predictions = 0
        total_predictions = 0
        prediction_history = []
        
        test_history = deque(maxlen=self.pattern_length)
        
        for crash_point in test_data:
            if len(test_history) == self.pattern_length:
                current_pattern = tuple(test_history)
                actual_category = self.categorize_crash(crash_point)
                
                if current_pattern in pattern_predictions:
                    predicted_category = pattern_predictions[current_pattern]['most_common']
                    confidence = pattern_predictions[current_pattern]['confidence']
                    
                    is_correct = predicted_category == actual_category
                    if is_correct:
                        correct_predictions += 1
                    
                    total_predictions += 1
                    prediction_history.append({
                        'pattern': current_pattern,
                        'predicted': predicted_category,
                        'actual': actual_category,
                        'correct': is_correct,
                        'confidence': confidence
                    })
            
            test_history.append(self.categorize_crash(crash_point))
        
        accuracy = (correct_predictions / total_predictions * 100) if total_predictions > 0 else 0
        
        random_guess_accuracy = 20.0
        
        return {
            'total_predictions': total_predictions,
            'correct_predictions': correct_predictions,
            'accuracy': accuracy,
            'random_guess_accuracy': random_guess_accuracy,
            'better_than_random': accuracy > random_guess_accuracy,
            'prediction_history': prediction_history[-10:]
        }


def run_pattern_analysis_demo(num_rounds: int = 1000):
    """
    Run a demonstration of pattern analysis and show it doesn't work.
    
    Args:
        num_rounds: Number of rounds to analyze
    """
    from rng_simulator import AviatorRNG
    
    print("\n" + "="*70)
    print("PATTERN ANALYSIS DEMONSTRATION")
    print("="*70 + "\n")
    
    print("This demo will:")
    print("1. Generate crash points using provably fair RNG")
    print("2. Train a pattern analyzer on first 70% of data")
    print("3. Test predictions on remaining 30% of data")
    print("4. Compare accuracy to random guessing\n")
    
    rng = AviatorRNG()
    rng.set_client_seed("pattern_demo")
    
    print(f"Generating {num_rounds} rounds...")
    all_crash_points = []
    for _ in range(num_rounds):
        round_data = rng.generate_round()
        all_crash_points.append(round_data['crash_point'])
    
    split_point = int(num_rounds * 0.7)
    training_data = all_crash_points[:split_point]
    testing_data = all_crash_points[split_point:]
    
    print(f"Training data: {len(training_data)} rounds")
    print(f"Testing data: {len(testing_data)} rounds\n")
    
    analyzer = PatternAnalyzer(pattern_length=5)
    
    print("Training pattern analyzer...")
    for cp in training_data:
        analyzer.add_crash_point(cp)
    
    patterns = analyzer.analyze_patterns()
    print(f"Found {len(patterns)} unique patterns\n")
    
    print("Top 5 most confident patterns:")
    print(f"{'Pattern':<30} {'Times Seen':>12} {'Confidence':>12}")
    print("-" * 70)
    
    sorted_patterns = sorted(
        patterns.items(),
        key=lambda x: x[1]['confidence'],
        reverse=True
    )[:5]
    
    for pattern, data in sorted_patterns:
        pattern_str = ' → '.join(pattern)
        print(f"{pattern_str:<30} {data['occurrences']:>12} {data['confidence']:>11.1f}%")
    
    print("\n" + "="*70)
    print("Testing predictions on unseen data...")
    print("="*70 + "\n")
    
    results = analyzer.test_prediction_accuracy(testing_data)
    
    print(f"Total Predictions Made: {results['total_predictions']}")
    print(f"Correct Predictions: {results['correct_predictions']}")
    print(f"Accuracy: {results['accuracy']:.2f}%")
    print(f"Random Guess Accuracy (baseline): {results['random_guess_accuracy']:.2f}%")
    
    if results['better_than_random']:
        diff = results['accuracy'] - results['random_guess_accuracy']
        print(f"\n✓ Accuracy is {diff:.2f}% better than random guessing")
        print("  (This is likely due to random variance with small sample size)")
    else:
        diff = results['random_guess_accuracy'] - results['accuracy']
        print(f"\n✗ Accuracy is {diff:.2f}% WORSE than random guessing")
    
    print("\n" + "="*70)
    print("CONCLUSION:")
    print("="*70)
    print("\nPattern-based prediction performs similar to random guessing.")
    print("This is because:")
    print("  • Each round is cryptographically independent")
    print("  • Past results do not influence future results")
    print("  • Patterns in random data are coincidental")
    print("  • No strategy can overcome the mathematical house edge")
    
    print("\n⚠️  WARNING: Any 'signal' service claiming to predict crashes")
    print("    is a SCAM. They cannot predict cryptographically random outcomes.")
    print("="*70 + "\n")


def demonstrate_gamblers_fallacy():
    """Demonstrate the Gambler's Fallacy with clear examples."""
    print("\n" + "="*70)
    print("GAMBLER'S FALLACY DEMONSTRATION")
    print("="*70 + "\n")
    
    print("The Gambler's Fallacy is the belief that past events affect")
    print("independent future events.\n")
    
    print("Example scenarios that are FALSE:")
    print("-" * 70)
    print("❌ '5 low crashes in a row, so next must be high'")
    print("   Reality: Each round is independent, odds unchanged\n")
    
    print("❌ 'Haven't seen 10x in 100 rounds, it's due'")
    print("   Reality: Every round has same probability, no memory\n")
    
    print("❌ 'This pattern appeared, so I know what's next'")
    print("   Reality: Patterns in random data are meaningless\n")
    
    print("Let's prove this with simulation:")
    print("-" * 70)
    
    from rng_simulator import AviatorRNG
    
    rng = AviatorRNG()
    rng.set_client_seed("fallacy_demo")
    
    high_after_low_streak = 0
    low_after_low_streak = 0
    total_low_streaks = 0
    
    crash_points = []
    for _ in range(1000):
        round_data = rng.generate_round()
        crash_points.append(round_data['crash_point'])
    
    threshold = 2.0
    
    for i in range(len(crash_points) - 5):
        five_round_streak = crash_points[i:i+5]
        next_round = crash_points[i+5]
        
        if all(cp < threshold for cp in five_round_streak):
            total_low_streaks += 1
            if next_round >= threshold:
                high_after_low_streak += 1
            else:
                low_after_low_streak += 1
    
    if total_low_streaks > 0:
        high_pct = (high_after_low_streak / total_low_streaks) * 100
        
        print(f"\nAfter 5 consecutive LOW crashes (< {threshold}x):")
        print(f"  Times this occurred: {total_low_streaks}")
        print(f"  Next was HIGH: {high_after_low_streak} times ({high_pct:.1f}%)")
        print(f"  Next was LOW: {low_after_low_streak} times ({100-high_pct:.1f}%)")
        
        print(f"\nExpected if truly random: ~50% HIGH, ~50% LOW")
        print(f"Actual result: {high_pct:.1f}% HIGH, {100-high_pct:.1f}% LOW")
        
        if 45 <= high_pct <= 55:
            print(f"\n✅ Results confirm independence! Past doesn't predict future.")
        else:
            print(f"\n⚠️  Sample size may be too small, but randomness still holds.")
    
    print("\n" + "="*70)
    print("KEY TAKEAWAY:")
    print("="*70)
    print("\nNo matter what happened in previous rounds, the next round's")
    print("probability distribution remains exactly the same.")
    print("\nThis is fundamental to provably fair systems!")
    print("="*70 + "\n")


def show_why_signals_are_scams():
    """Explain why prediction signals/bots are scams."""
    print("\n" + "="*70)
    print("WHY 'PREDICTION SIGNALS' ARE SCAMS")
    print("="*70 + "\n")
    
    print("Many services claim to predict Aviator crashes. Here's why they're fake:\n")
    
    print("1. CRYPTOGRAPHIC IMPOSSIBILITY")
    print("-" * 70)
    print("   • Crash points use SHA-256 cryptographic hashing")
    print("   • Server seed is secret until after the round")
    print("   • Breaking SHA-256 in real-time is mathematically impossible")
    print("   • Even with supercomputers, would take billions of years\n")
    
    print("2. HOW THEY ACTUALLY WORK (Scam Tactics)")
    print("-" * 70)
    print("   • Send different predictions to different people")
    print("   • Show only winning predictions, hide losing ones")
    print("   • Use Martingale system (double bet after loss)")
    print("   • Eventually leads to catastrophic losses")
    print("   • Take money for 'VIP signals' then disappear\n")
    
    print("3. SURVIVORSHIP BIAS")
    print("-" * 70)
    print("   • Only show successful predictions publicly")
    print("   • Failures are hidden or deleted")
    print("   • Creates illusion of accuracy")
    print("   • Real accuracy is no better than random\n")
    
    print("4. PSYCHOLOGICAL MANIPULATION")
    print("-" * 70)
    print("   • Prey on desperate gamblers")
    print("   • Use FOMO (fear of missing out)")
    print("   • Claim 'insider access' (impossible)")
    print("   • Show fake testimonials and earnings\n")
    
    print("5. MATHEMATICAL PROOF IT'S IMPOSSIBLE")
    print("-" * 70)
    print("   • House edge ensures casino profit")
    print("   • Even perfect prediction can't overcome house edge")
    print("   • RNG is cryptographically secure")
    print("   • Each round is provably independent\n")
    
    print("="*70)
    print("🚨 RED FLAGS OF SCAM SIGNALS:")
    print("="*70)
    print("  • Charging money for 'premium' predictions")
    print("  • Guaranteeing wins or high accuracy")
    print("  • Claiming 'inside' or 'hacked' information")
    print("  • Showing only winning screenshots")
    print("  • Pressure tactics ('limited spots', 'act now')")
    print("  • No verifiable track record")
    print("\n" + "="*70)
    print("PROTECT YOURSELF:")
    print("="*70)
    print("  ✓ Understand the math - house edge always wins")
    print("  ✓ Don't pay for prediction services")
    print("  ✓ Don't believe claims of 'cracking' the game")
    print("  ✓ Set strict loss limits if you play")
    print("  ✓ Treat gambling as entertainment, not income")
    print("="*70 + "\n")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Aviator Pattern Analyzer - Educational Demonstration'
    )
    parser.add_argument(
        '-r', '--rounds',
        type=int,
        default=1000,
        help='Number of rounds to analyze (default: 1000)'
    )
    parser.add_argument(
        '--demo',
        action='store_true',
        help='Run pattern analysis demo'
    )
    parser.add_argument(
        '--fallacy',
        action='store_true',
        help='Demonstrate Gambler\'s Fallacy'
    )
    parser.add_argument(
        '--scams',
        action='store_true',
        help='Explain why prediction signals are scams'
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help='Run all demonstrations'
    )
    
    args = parser.parse_args()
    
    if len(sys.argv) == 1 or args.all:
        args.demo = True
        args.fallacy = True
        args.scams = True
    
    if args.demo:
        run_pattern_analysis_demo(args.rounds)
    
    if args.fallacy:
        demonstrate_gamblers_fallacy()
    
    if args.scams:
        show_why_signals_are_scams()


if __name__ == '__main__':
    main()
