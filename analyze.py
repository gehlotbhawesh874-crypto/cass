#!/usr/bin/env python3
"""
Main entry point for Aviator Analysis
Provides easy access to all analysis tools.
"""

import sys


def print_menu():
    """Display main menu."""
    print("\n" + "="*70)
    print("AVIATOR CRASH GAME ANALYSIS - EDUCATIONAL TOOL")
    print("="*70)
    print("\n⚠️  FOR EDUCATIONAL PURPOSES ONLY ⚠️\n")
    print("Choose an analysis to run:\n")
    print("1. RNG Simulator & Verification Demo")
    print("2. House Edge Calculator & Explanation")
    print("3. Statistical Analysis")
    print("4. Pattern Analyzer (Why Prediction Fails)")
    print("5. Complete Analysis Report")
    print("6. Quick Demo (All Tools)")
    print("0. Exit")
    print("\n" + "="*70)


def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        if sys.argv[1] in ['--help', '-h']:
            print("\nAviator Analysis - Educational Tool")
            print("\nUsage:")
            print("  python analyze.py              # Interactive menu")
            print("  python analyze.py 1            # Run specific tool")
            print("\nTools:")
            print("  1 - RNG Simulator")
            print("  2 - House Edge Calculator")
            print("  3 - Statistical Analysis")
            print("  4 - Pattern Analyzer")
            print("  5 - Complete Analysis")
            print("  6 - Quick Demo")
            print("\nFor more options, run each tool directly:")
            print("  python src/rng_simulator.py --help")
            print("  python src/house_edge_calculator.py --help")
            print("  python src/statistical_analysis.py --help")
            print("  python src/pattern_analyzer.py --help")
            print("  python src/complete_analysis.py --help")
            print()
            return
        
        try:
            choice = int(sys.argv[1])
        except ValueError:
            print(f"Error: Invalid choice '{sys.argv[1]}'")
            print("Run 'python analyze.py --help' for usage.")
            return
    else:
        print_menu()
        try:
            choice = int(input("\nEnter your choice (0-6): "))
        except (ValueError, KeyboardInterrupt):
            print("\nExiting...")
            return
    
    print()
    
    if choice == 1:
        print("Running RNG Simulator with verification demo...\n")
        from src.rng_simulator import main as rng_main
        sys.argv = ['rng_simulator.py', '--demo', '-r', '50']
        rng_main()
    
    elif choice == 2:
        print("Running House Edge Calculator...\n")
        from src.house_edge_calculator import main as house_main
        sys.argv = ['house_edge_calculator.py', '--all']
        house_main()
    
    elif choice == 3:
        print("Running Statistical Analysis...\n")
        from src.statistical_analysis import main as stats_main
        sys.argv = ['statistical_analysis.py', '-n', '500']
        stats_main()
    
    elif choice == 4:
        print("Running Pattern Analyzer...\n")
        from src.pattern_analyzer import main as pattern_main
        sys.argv = ['pattern_analyzer.py', '--all']
        pattern_main()
    
    elif choice == 5:
        print("Generating Complete Analysis Report...\n")
        from src.complete_analysis import main as complete_main
        sys.argv = ['complete_analysis.py', '-r', '1000']
        complete_main()
    
    elif choice == 6:
        print("Running Quick Demo of All Tools...\n")
        print("\n" + "="*70)
        print("1/4: RNG SIMULATOR DEMO")
        print("="*70)
        from src.rng_simulator import demo_verification
        demo_verification()
        
        print("\n" + "="*70)
        print("2/4: HOUSE EDGE EXPLANATION")
        print("="*70)
        from src.house_edge_calculator import explain_house_edge
        explain_house_edge()
        
        print("\n" + "="*70)
        print("3/4: WHY SIGNALS ARE SCAMS")
        print("="*70)
        from src.pattern_analyzer import show_why_signals_are_scams
        show_why_signals_are_scams()
        
        print("\n" + "="*70)
        print("4/4: QUICK STATISTICAL ANALYSIS")
        print("="*70)
        from src.rng_simulator import AviatorRNG
        rng = AviatorRNG()
        rng.set_client_seed("quick_demo")
        crash_points = []
        for _ in range(100):
            round_data = rng.generate_round()
            crash_points.append(round_data['crash_point'])
        
        from src.statistical_analysis import display_distribution_analysis
        display_distribution_analysis(crash_points)
        
        print("\n" + "="*70)
        print("DEMO COMPLETE")
        print("="*70)
        print("\nFor detailed analysis, run individual tools.")
        print("See QUICK_START.md for more information.\n")
    
    elif choice == 0:
        print("Exiting...\n")
        return
    
    else:
        print(f"Invalid choice: {choice}")
        print("Please choose a number between 0 and 6.\n")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Exiting...\n")
        sys.exit(0)
