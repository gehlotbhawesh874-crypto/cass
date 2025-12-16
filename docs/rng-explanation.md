# RNG and Provably Fair System Explained

## What is RNG?

**RNG** stands for **Random Number Generator**. In Aviator and similar games, the RNG determines the crash point for each round.

## Types of RNG

### 1. True Random Number Generators (TRNG)
- Based on physical phenomena (atmospheric noise, radioactive decay)
- Truly unpredictable
- Slow and expensive
- Not commonly used in online games

### 2. Pseudo-Random Number Generators (PRNG)
- Algorithmic generation based on seed value
- Deterministic (same seed = same sequence)
- Fast and efficient
- Used in most online games
- Cryptographically secure when properly implemented

## Provably Fair Technology

Aviator uses **Provably Fair** technology, which allows players to verify that results weren't manipulated.

### Core Concept

```
Known Before Round:
- Client Seed (visible to player)
- Server Seed Hash (hashed, visible to player)

Unknown Before Round:
- Server Seed (revealed after round)

After Round:
- Server Seed revealed
- Player can verify the result was predetermined
```

### Why This Matters

1. **Casino Can't Cheat**: Server seed is committed before the round (via hash)
2. **Predetermined**: Result is determined before players bet
3. **Verifiable**: Anyone can check the math after the round
4. **Transparent**: Algorithm is publicly documented

## The Algorithm

### Step 1: Seed Generation

```python
import hashlib
import secrets

# Server generates a random seed (before round)
server_seed = secrets.token_hex(32)  # 64 character hex string
# Example: "7b8e9f2a1c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f"

# Server publishes the hash (so it can't be changed later)
server_seed_hash = hashlib.sha256(server_seed.encode()).hexdigest()
# Example: "a3f5d8c9e2b4f7a1d6c8e9f2b5a7d3c6e9f1b4a7d2c5e8f1b3a6d9c2e5f8b1a4"

# Client seed (player can set this or use default)
client_seed = "player_chosen_seed_or_random_default"

# Nonce (round number, increments each round)
nonce = 12345
```

### Step 2: Generate Random Value

```python
# Combine all seeds and nonce
combined = f"{server_seed}:{client_seed}:{nonce}"

# Create SHA-256 hash
hash_result = hashlib.sha256(combined.encode()).hexdigest()
# Example: "d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5"

# Take first 8 characters and convert to decimal
hex_value = hash_result[:8]  # "d4e5f6a7"
decimal_value = int(hex_value, 16)  # 3571283623

# Normalize to 0-1 range
max_value = 16**8  # 4294967296 (maximum value for 8 hex characters)
random_float = decimal_value / max_value  # 0.8312... (example)
```

### Step 3: Calculate Crash Point

```python
# Apply house edge
house_edge = 0.03  # 3%
adjusted_random = random_float * (1 - house_edge)

# Use inverse exponential distribution
# This creates the distribution where low multipliers are more common
if adjusted_random >= 0.99:
    crash_point = 1.00  # Minimum crash point
else:
    crash_point = 0.99 / (1 - adjusted_random)

# Round to 2 decimal places
crash_point = round(crash_point, 2)

# Cap at maximum (usually 10,000x or 1,000,000x)
crash_point = min(crash_point, 10000.00)
```

### Complete Implementation

```python
import hashlib
import secrets

def generate_aviator_crash_point(server_seed, client_seed, nonce, house_edge=0.03):
    """
    Generate a provably fair crash point for Aviator game.
    
    Args:
        server_seed: Secret seed from server (revealed after round)
        client_seed: Public seed from client
        nonce: Round number
        house_edge: House edge percentage (default 3%)
    
    Returns:
        Crash point multiplier (e.g., 2.48)
    """
    # Step 1: Combine seeds
    combined = f"{server_seed}:{client_seed}:{nonce}"
    
    # Step 2: Hash the combination
    hash_result = hashlib.sha256(combined.encode()).hexdigest()
    
    # Step 3: Convert to random float (0-1)
    hex_value = hash_result[:8]
    decimal_value = int(hex_value, 16)
    random_float = decimal_value / (16**8)
    
    # Step 4: Apply house edge
    adjusted_random = random_float * (1 - house_edge)
    
    # Step 5: Calculate crash point using inverse exponential
    if adjusted_random >= 0.99:
        crash_point = 1.00
    else:
        crash_point = 0.99 / (1 - adjusted_random)
    
    # Step 6: Round and cap
    crash_point = round(crash_point, 2)
    crash_point = min(crash_point, 10000.00)
    
    return crash_point

# Example usage
server_seed = "7b8e9f2a1c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f"
client_seed = "player_seed_123"
nonce = 1

crash_point = generate_aviator_crash_point(server_seed, client_seed, nonce)
print(f"Crash point: {crash_point}x")
```

## Verification Process

After a round ends, players can verify fairness:

### Step-by-Step Verification

1. **Get the seeds**:
   - Server seed (now revealed): `7b8e9f2a1c3d4e5f...`
   - Client seed (you knew this): `player_seed_123`
   - Nonce (round number): `1`

2. **Verify server seed hash**:
   ```python
   revealed_seed = "7b8e9f2a1c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f"
   hash_of_revealed = hashlib.sha256(revealed_seed.encode()).hexdigest()
   
   # Compare with the hash shown before the round
   pre_round_hash = "a3f5d8c9e2b4f7a1d6c8e9f2b5a7d3c6e9f1b4a7d2c5e8f1b3a6d9c2e5f8b1a4"
   
   assert hash_of_revealed == pre_round_hash  # Must match!
   ```

3. **Recalculate crash point**:
   ```python
   calculated_crash = generate_aviator_crash_point(
       revealed_seed,
       "player_seed_123",
       1
   )
   
   actual_crash = 2.48  # What actually happened
   
   assert calculated_crash == actual_crash  # Must match!
   ```

4. **Result**:
   - If everything matches → **FAIR** ✓
   - If anything differs → **MANIPULATED** ✗

## Why You Can't Predict the Future

Even though the system is deterministic, prediction is impossible because:

### 1. Server Seed is Secret
- The server seed is generated using cryptographically secure random number generator
- It's kept secret until after the round ends
- Without it, you cannot calculate the crash point

### 2. Cryptographic Hash Function (SHA-256)
- One-way function: easy to compute forward, impossible to reverse
- Given hash, cannot determine original input
- Changing even 1 bit in input produces completely different hash
- No known method to "crack" SHA-256 in reasonable time

### 3. Key Space is Enormous
```
Server seed length: 64 hex characters
Possible combinations: 16^64 = 1.34 × 10^77

For comparison:
- Atoms in observable universe: ~10^80
- Bitcoin mining attempts per year: ~10^22
- Time to brute force: Trillions of years
```

### 4. Each Round is Independent
- New server seed generated every round
- No correlation between rounds
- Past results don't influence future results
- This is the **Gambler's Fallacy**

## Common Misconceptions

### ❌ "I can see patterns"
- Human brains are wired to see patterns even in random data
- Any apparent pattern is coincidence
- Past results don't predict future results

### ❌ "After 5 low crashes, a high one is due"
- This is the Gambler's Fallacy
- Each round is independent
- A fair coin flipped heads 10 times still has 50% chance of heads on flip 11

### ❌ "Prediction bots/signals work"
- They cannot access the server seed before the round
- Cannot reverse SHA-256 hashes
- They rely on scamming, not actual prediction
- Often use Martingale systems that eventually fail catastrophically

### ❌ "The game is rigged"
- Provably fair means you can verify every round
- The house doesn't need to cheat - house edge guarantees profit
- Rigging would destroy their reputation and license

### ❌ "I can hack the server"
- Server seeds are generated server-side
- Client has no access to server seed before round
- Hacking is illegal and servers have strong security
- Even if you could see the seed, you'd be caught instantly

## Security Features

### Commitment Scheme
```
Before Round:
Server: "I've chosen a number. Here's its hash: abc123..."
Player: "OK, I'm betting on this round."

After Round:
Server: "The number was 456. Check the hash matches!"
Player: Verifies hash of 456 = abc123...

If hashes don't match = Casino tried to cheat!
```

### Client Seed Control
- Players can set their own client seed
- Prevents server from pre-computing favorable outcomes
- Server can't know the final hash until player sets seed

### Nonce Increment
- Nonce increments each round
- Prevents reusing the same seed combination
- Creates unique result for each round

## Statistical Properties

A properly implemented RNG should show:

### 1. Uniform Distribution (of hash outputs)
- Each hash value equally likely
- No bias toward certain ranges
- Passes chi-square test

### 2. Independence
- Each round independent of others
- No autocorrelation
- Passes run tests

### 3. Expected Distribution (of crash points)
```
E[Crash Point] = 1 / (1 - house_edge)

With 3% house edge:
E[Crash Point] = 1 / 0.97 = 1.0309...

But due to exponential distribution:
- Median crash: ~1.47x
- Mean crash: Infinite (theoretical)
- Trimmed mean: ~2.5-3x (excluding extreme outliers)
```

### 4. Long-term RTP
```
Expected RTP = (1 - house_edge) × 100%
With 3% house edge: RTP = 97%

Over 10,000 rounds, total returned should approach 97% of total wagered.
```

## Testing RNG Quality

### Chi-Square Test
Tests if distribution matches expected distribution.

### Runs Test
Tests for non-randomness by checking for runs of consecutive values.

### Autocorrelation Test
Tests if results are correlated with previous results (they shouldn't be).

### Entropy Test
Measures randomness - should be high.

## Alternative Implementations

Some crash games use variations:

### Blockchain-Based
- Uses blockchain block hashes as seeds
- Publicly verifiable on blockchain
- Slower (must wait for block)

### Multi-Party Computation
- Multiple parties contribute to seed
- No single party controls outcome
- More complex but more trustworthy

### Hardware RNG
- Uses physical random sources
- Combined with cryptographic hashing
- More expensive but truly random

## Red Flags (Signs of Unfair RNG)

🚩 **No seed verification available**
🚩 **Can't change client seed**
🚩 **Seeds not revealed after rounds**
🚩 **Algorithm not publicly documented**
🚩 **Statistical anomalies in results**
🚩 **Unlicensed casino**

## Conclusion

Provably fair RNG in Aviator:
- ✅ Mathematically sound
- ✅ Verifiable by players
- ✅ Impossible to predict
- ✅ Resistant to manipulation
- ✅ Cryptographically secure

The system is fair, but the house edge ensures the casino profits. The best strategy is to understand the mathematics and make informed decisions about whether to play at all.

**Remember**: Fair doesn't mean profitable. Even a perfectly fair game with a house edge will lose you money in the long run.
