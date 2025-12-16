# Probability Theory in Aviator

## Introduction

This document explains the probability theory behind Aviator crash game, helping you understand why the game works the way it does and why prediction is impossible.

## Basic Probability Concepts

### Sample Space
The set of all possible outcomes. For Aviator:
```
Sample Space = {1.00x, 1.01x, 1.02x, ..., 10,000.00x}
```

### Event
A specific outcome or set of outcomes. Examples:
- "Crash at exactly 2.00x"
- "Crash between 1.00x and 1.50x"
- "Crash above 10.00x"

### Probability
A number between 0 and 1 representing likelihood:
- 0 = impossible
- 1 = certain
- 0.5 = 50% chance

## Probability Distribution

Aviator uses an **exponential distribution** modified by the house edge.

### Why Exponential Distribution?

Exponential distributions are characterized by:
- Many low values
- Few high values
- "Memoryless" property (perfect for casino games)

### The Formula

```
P(X ≥ x) = e^(-λx)
```

Where:
- P(X ≥ x) = Probability crash point is at least x
- λ = Rate parameter (determines distribution shape)
- e = Euler's number (≈ 2.718)

### With House Edge

```
P(X ≥ x) = e^(-λx) × (1 - house_edge)
```

For 3% house edge:
```
P(X ≥ x) = e^(-λx) × 0.97
```

## Calculating Specific Probabilities

### Probability of Reaching Specific Multipliers

For simplicity, using the approximation:
```
P(Crash ≥ x) ≈ (1/x) × (1 - house_edge)
```

With 3% house edge:

| Multiplier | Probability | Frequency |
|------------|-------------|-----------|
| 1.20x | 80.8% | 4 out of 5 rounds |
| 1.50x | 64.7% | 2 out of 3 rounds |
| 2.00x | 48.5% | 1 out of 2 rounds |
| 3.00x | 32.3% | 1 out of 3 rounds |
| 5.00x | 19.4% | 1 out of 5 rounds |
| 10.00x | 9.7% | 1 out of 10 rounds |
| 50.00x | 1.9% | 1 out of 50 rounds |
| 100.00x | 0.97% | 1 out of 100 rounds |

### Probability of Specific Range

```
P(a ≤ X < b) = P(X ≥ a) - P(X ≥ b)
```

Example: Probability of crashing between 2.00x and 3.00x:
```
P(2.00x ≤ X < 3.00x) = P(X ≥ 2.00x) - P(X ≥ 3.00x)
                      = 0.485 - 0.323
                      = 0.162 or 16.2%
```

## Expected Value (EV)

Expected Value is the average outcome over many trials.

### Formula

```
EV = Σ [Probability × Value]
```

### For a Specific Strategy

If you always cash out at multiplier M with bet size B:

```
Win Probability = P(X ≥ M)
Win Amount = B × M
Loss Probability = 1 - P(X ≥ M)
Loss Amount = B

EV = [P(X ≥ M) × B × M] - [(1 - P(X ≥ M)) × B]
```

### Example Calculation

Bet: $10
Target: 2.00x
House Edge: 3%

```
P(X ≥ 2.00x) = 0.485
Win Amount = $10 × 2.00 = $20
Loss Amount = $10

EV = (0.485 × $20) - (0.515 × $10)
   = $9.70 - $5.15
   = $4.55

But we paid $10 to play, so:
Net EV = $4.55 - $10 = -$0.30
```

**Every bet has negative expected value due to house edge.**

## Variance and Standard Deviation

### Variance
Measures how spread out the results are.

High variance in Aviator means:
- Wide range of possible outcomes
- Can win big or lose big
- Results are unpredictable in short term

### Standard Deviation
Square root of variance, measured in same units as the data.

For Aviator crash points:
- Mean: ~2.5x (varies by implementation)
- Median: ~1.47x
- Standard Deviation: ~5-10x (very high!)

High standard deviation = high volatility

## Independent Events

**Critical Concept**: Each Aviator round is independent.

### What Independence Means

```
P(A and B) = P(A) × P(B)
```

The outcome of round 2 does NOT depend on round 1.

### Example

Round 1 crashes at 1.10x
Round 2 probability distribution: **UNCHANGED**

This is proven by the cryptographic hashing:
- New server seed each round
- Each hash is independent
- No correlation between rounds

## Conditional Probability (Doesn't Apply Here!)

Many gamblers think:
```
"Given 5 low crashes, what's P(high crash next)?"
```

In Aviator:
```
P(High | 5 Lows) = P(High)
```

The condition "5 lows" does NOT change the probability!

## The Law of Large Numbers

Over many trials, the average outcome approaches the expected value.

### Short Term (10-100 rounds)
- High variance
- Can be way above or below expectation
- "Luck" dominates

### Long Term (10,000+ rounds)
- Low variance
- Converges to expected value
- Mathematics dominates

### For Players

```
Small number of rounds: Might win or lose big
Large number of rounds: Will lose ~3% of total wagered
```

## The Martingale Fallacy

**Strategy**: Double your bet after each loss.

**Logic**: "Eventually I'll win and recover losses."

### Why It Fails

1. **Exponential Growth**
```
Bet 1: $10
Bet 2: $20
Bet 3: $40
Bet 4: $80
Bet 5: $160
Bet 6: $320
Bet 7: $640
Bet 8: $1,280
Bet 9: $2,560
Bet 10: $5,120

After 10 losses: Need $10,230 to continue
To recover initial $10!
```

2. **Table Limits**: Casinos have maximum bets

3. **Bankroll Limits**: You'll run out of money

4. **House Edge Still Applies**: Even when you win, EV is negative

### Mathematical Proof of Failure

```
Probability of losing 10 times in a row at 2.00x target:
P(10 losses) = (1 - 0.485)^10 = 0.000707 or 0.07%

Seems rare, but with many players:
If 10,000 players use this strategy for 100 rounds each,
~7 will hit this catastrophic loss sequence!
```

## The Gambler's Fallacy

**Fallacy**: "If it hasn't happened in a while, it's 'due' to happen."

### Examples in Aviator

❌ "Haven't seen 10x in 100 rounds, so it's coming"
❌ "5 low crashes, high crash must be next"
❌ "This pattern predicts the next crash"

### Why It's Wrong

Each round has the SAME probability distribution, regardless of history.

### Mathematical Proof

```
Let A = "Low crash" (< 2.00x)
P(A) = 0.515 (with 3% house edge)

After seeing 5 low crashes:
P(A on round 6) = 0.515  (UNCHANGED!)

Not:
P(A on round 6) ≠ Lower probability
P(A on round 6) ≠ "Due for high crash"
```

The system has no memory!

## Simulation: Law of Large Numbers

Let's simulate always cashing out at 2.00x with $10 bets:

### Expected Results

```
House Edge: 3%
P(Win) = 48.5%
Expected Loss per Bet = $0.30

After 1,000 bets ($10,000 wagered):
Expected Total Loss = $300
Expected Return = $9,700
Expected RTP = 97%
```

### Actual Results (Simulation)

```
Rounds: 1,000
Wins: 478 (47.8%)
Losses: 522 (52.2%)
Total Wagered: $10,000
Total Won: $9,560
Total Lost: $440
Actual RTP: 95.6%
```

Results close to expected, with some variance.

## Kelly Criterion (Still Doesn't Help)

Kelly Criterion determines optimal bet size for favorable games.

### Formula

```
f* = (bp - q) / b
```

Where:
- f* = fraction of bankroll to bet
- b = odds received on bet
- p = probability of winning
- q = probability of losing (1-p)

### For Aviator at 2.00x

```
b = 1 (you get 2x your bet, net gain 1x)
p = 0.485
q = 0.515

f* = (1 × 0.485 - 0.515) / 1
   = (0.485 - 0.515) / 1
   = -0.03

NEGATIVE RESULT = DON'T BET!
```

Kelly Criterion correctly identifies Aviator as unprofitable.

## Probability Trees

### Example: Two Consecutive Rounds at 2.00x Target

```
              Round 1
              /    \
           Win    Lose
          48.5%  51.5%
          /  \     /  \
        Win Lose Win Lose
       48.5% 51.5% 48.5% 51.5%

Outcomes:
- Win both: 48.5% × 48.5% = 23.5%
- Win first, lose second: 48.5% × 51.5% = 25.0%
- Lose first, win second: 51.5% × 48.5% = 25.0%
- Lose both: 51.5% × 51.5% = 26.5%
```

Notice: Losing both is most likely!

## Central Limit Theorem

With many bets, total profit/loss approaches normal distribution:

```
Mean = -3% × Total Wagered
Standard Deviation = σ × √n

Where:
σ = standard deviation per bet
n = number of bets
```

### Implications

- Your results will cluster around -3% loss
- Extreme wins/losses become less likely with more bets
- Long-term play guarantees loss approaching house edge

## Conclusion

The probability theory behind Aviator shows:

1. ✅ **House edge guarantees casino profit**
2. ✅ **Each round is independent (provably)**
3. ✅ **All strategies have negative expected value**
4. ✅ **Long-term play always favors the house**
5. ✅ **Short-term wins are possible but don't indicate skill**

Understanding the math helps make informed decisions about whether to play and how much to risk.

**Remember**: Mathematics doesn't lie. The house edge is real and inescapable.

## Further Reading

- "The Theory of Gambling and Statistical Logic" by Richard Epstein
- "Fooled by Randomness" by Nassim Taleb
- "The Mathematics of Gambling" by Edward Thorp
- Online course: Khan Academy - Probability and Statistics
