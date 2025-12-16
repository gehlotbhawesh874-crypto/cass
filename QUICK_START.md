# Quick Start Guide

## 🚀 Get Started in 5 Minutes

This guide will help you quickly understand and use the Aviator analysis tools.

## Installation

### Prerequisites
- Python 3.8 or higher
- No external libraries required (uses Python standard library)

### Clone and Setup

```bash
git clone <repository-url>
cd aviator-analysis

# No pip install needed! Everything uses standard library.
```

## Basic Usage

### 1. Understand How RNG Works

Run the RNG simulator with verification demo:

```bash
python src/rng_simulator.py --demo
```

This shows:
- How server and client seeds work
- The hashing process
- How to verify a round was fair

### 2. Simulate Rounds

Generate and analyze 1000 rounds:

```bash
python src/rng_simulator.py --rounds 1000
```

You'll see:
- Distribution of crash points
- Statistics (mean, median, min, max)
- Breakdown by multiplier ranges

### 3. Understand House Edge

Run the house edge calculator:

```bash
python src/house_edge_calculator.py --all
```

This explains:
- What house edge means
- RTP (Return to Player)
- Why all strategies lose long-term
- Simulated gaming session

### 4. Statistical Analysis

Analyze patterns and randomness:

```bash
python src/statistical_analysis.py --generate 1000
```

This performs:
- Distribution analysis
- Runs testing
- Independence verification
- Gambler's fallacy demonstration

### 5. Pattern Analysis (Why Prediction Fails)

See why "prediction signals" don't work:

```bash
python src/pattern_analyzer.py --all
```

This demonstrates:
- Pattern detection in random data
- Why patterns have no predictive value
- Why signal services are scams
- Gambler's fallacy explained

## Quick Commands Reference

```bash
# RNG Simulator
python src/rng_simulator.py                    # Default 100 rounds
python src/rng_simulator.py -r 500            # 500 rounds
python src/rng_simulator.py -r 100 -v         # Verbose output
python src/rng_simulator.py -d                # Verification demo
python src/rng_simulator.py -r 1000 -e 0.04   # 4% house edge

# House Edge Calculator
python src/house_edge_calculator.py --explain  # Explain house edge
python src/house_edge_calculator.py --compare  # Compare strategies
python src/house_edge_calculator.py --simulate # Simulate session
python src/house_edge_calculator.py --rtp      # RTP comparison
python src/house_edge_calculator.py --all      # All analyses

# Statistical Analysis
python src/statistical_analysis.py             # Default 500 rounds
python src/statistical_analysis.py -n 1000     # Generate 1000 rounds
python src/statistical_analysis.py -f data.csv # Analyze CSV file

# Pattern Analyzer
python src/pattern_analyzer.py --demo          # Pattern analysis demo
python src/pattern_analyzer.py --fallacy       # Gambler's fallacy
python src/pattern_analyzer.py --scams         # Why signals are scams
python src/pattern_analyzer.py --all           # All demonstrations
python src/pattern_analyzer.py -r 2000         # Use 2000 rounds
```

## Understanding the Output

### Distribution Analysis

```
Distribution by Range:
Range            Count   Percentage              Bar
----------------------------------------------------------
1.00x - 1.50x     495      49.50% ████████████████████████
1.50x - 2.00x     203      20.30% ██████████
2.00x - 5.00x     231      23.10% ███████████
5.00x - 10.00x     53       5.30% ██
10.00x+            18       1.80% ▌
```

This shows how crash points are distributed. Lower multipliers are much more common.

### Expected Value

```
Strategy         Win Prob    Expected Win    EV per Bet
------------------------------------------------------------
Conservative       64.67%         $12.93          -$0.30
Moderate           48.50%         $19.40          -$0.30
Aggressive         19.40%         $97.00          -$0.30
```

All strategies have negative EV due to house edge!

### Independence Test

```
After ABOVE median crash:
  Next was ABOVE: 125 times (50.2%)
  Next was BELOW: 124 times (49.8%)
```

~50/50 split proves independence - past doesn't affect future.

## Example Workflow

### Understanding the Game

1. Read `README.md` for overview
2. Read `docs/game-mechanics.md` for detailed mechanics
3. Read `docs/rng-explanation.md` to understand provably fair

### Analyzing the Mathematics

1. Run `rng_simulator.py --demo` to see how it works
2. Run `house_edge_calculator.py --all` to understand house edge
3. Read `docs/probability-theory.md` for the math

### Testing Theories

1. Run `statistical_analysis.py` to see patterns in random data
2. Run `pattern_analyzer.py --all` to see why prediction fails
3. Understand why no strategy beats house edge

## Key Concepts to Understand

### 1. Provably Fair
Every round can be verified using cryptographic hashing. The casino cannot cheat.

### 2. House Edge
The mathematical advantage casino has (typically 3%). This ensures casino profit long-term.

### 3. Independence
Each round is completely independent. Past results don't influence future results.

### 4. Negative Expected Value
Every bet has negative EV. Over many bets, you'll lose money on average.

### 5. Variance
Short-term results vary widely. Long-term results converge to house edge.

## Common Questions

### Q: Can I predict the next crash?
**A:** No. The server seed is secret and cryptographically secure. Prediction is mathematically impossible.

### Q: What about patterns?
**A:** Patterns appear in all random data but have no predictive value. See `pattern_analyzer.py --demo`.

### Q: Do signal services work?
**A:** No, they're scams. See `pattern_analyzer.py --scams` for detailed explanation.

### Q: What's the best strategy?
**A:** All strategies lose to house edge long-term. The best strategy is not to play or play for entertainment with strict limits.

### Q: Can I verify rounds are fair?
**A:** Yes! Every round can be verified using the revealed server seed. See `rng_simulator.py --demo`.

### Q: What's RTP?
**A:** Return to Player. With 3% house edge, RTP is 97%. You get back $97 for every $100 wagered (on average).

## Educational Goals

This project aims to:

✅ Explain how crash games work mathematically
✅ Demonstrate provably fair technology
✅ Show why prediction is impossible
✅ Explain house edge and RTP
✅ Debunk gambling myths and scams
✅ Promote responsible gaming understanding

## Warning

⚠️ **This project is for educational purposes only.**

- Do not use for actual gambling
- No strategy can overcome house edge
- Gambling can be addictive
- Only gamble what you can afford to lose
- Seek help if gambling becomes a problem

## Next Steps

1. ✅ Run all the tools to understand the mechanics
2. ✅ Read the documentation in `docs/`
3. ✅ Understand the mathematics
4. ✅ Share knowledge to help others avoid scams

## Support

For gambling addiction help:
- National Problem Gambling Helpline: 1-800-522-4700
- Visit: www.ncpgambling.org

## Contributing

Want to improve this educational resource?
- Add more statistical tests
- Improve documentation
- Add visualizations
- Fix bugs

See `README.md` for contribution guidelines.

---

**Remember**: Understanding the mathematics is the first step to making informed decisions about gambling.
