#!/usr/bin/env python3
"""
Aviator RNG Simulator
Simulates the provably fair random number generation used in Aviator crash game.
Educational purpose only.
"""

import hashlib
import secrets
import argparse
from typing import Tuple


class AviatorRNG:
    """Simulates Aviator's provably fair RNG system."""
    
    def __init__(self, house_edge: float = 0.03, max_multiplier: float = 10000.0):
        """
        Initialize the RNG simulator.
        
        Args:
            house_edge: House edge as decimal (0.03 = 3%)
            max_multiplier: Maximum possible multiplier
        """
        self.house_edge = house_edge
        self.max_multiplier = max_multiplier
        self.server_seed = None
        self.server_seed_hash = None
        self.client_seed = None
        self.nonce = 0
    
    def generate_server_seed(self) -> Tuple[str, str]:
        """
        Generate a new server seed and its hash.
        
        Returns:
            Tuple of (server_seed, server_seed_hash)
        """
        self.server_seed = secrets.token_hex(32)
        self.server_seed_hash = hashlib.sha256(self.server_seed.encode()).hexdigest()
        return self.server_seed, self.server_seed_hash
    
    def set_client_seed(self, seed: str = None) -> str:
        """
        Set the client seed (player controlled).
        
        Args:
            seed: Client seed string, or None to generate random
        
        Returns:
            The client seed
        """
        if seed is None:
            self.client_seed = secrets.token_hex(16)
        else:
            self.client_seed = seed
        return self.client_seed
    
    def calculate_crash_point(self, server_seed: str, client_seed: str, nonce: int) -> float:
        """
        Calculate crash point using provably fair algorithm.
        
        Args:
            server_seed: Server's secret seed
            client_seed: Client's public seed
            nonce: Round number
        
        Returns:
            Crash point multiplier
        """
        combined = f"{server_seed}:{client_seed}:{nonce}"
        hash_result = hashlib.sha256(combined.encode()).hexdigest()
        
        hex_value = hash_result[:8]
        decimal_value = int(hex_value, 16)
        random_float = decimal_value / (16**8)
        
        adjusted_random = random_float * (1 - self.house_edge)
        
        if adjusted_random >= 0.99:
            crash_point = 1.00
        else:
            crash_point = 0.99 / (1 - adjusted_random)
        
        crash_point = round(crash_point, 2)
        crash_point = min(crash_point, self.max_multiplier)
        
        return crash_point
    
    def generate_round(self) -> dict:
        """
        Generate a complete round with all data.
        
        Returns:
            Dictionary with round information
        """
        if self.server_seed is None:
            self.generate_server_seed()
        if self.client_seed is None:
            self.set_client_seed()
        
        crash_point = self.calculate_crash_point(
            self.server_seed,
            self.client_seed,
            self.nonce
        )
        
        round_data = {
            'nonce': self.nonce,
            'server_seed': self.server_seed,
            'server_seed_hash': self.server_seed_hash,
            'client_seed': self.client_seed,
            'crash_point': crash_point
        }
        
        self.nonce += 1
        self.generate_server_seed()
        
        return round_data
    
    def verify_round(self, server_seed: str, client_seed: str, nonce: int, 
                     claimed_crash: float, claimed_hash: str) -> bool:
        """
        Verify that a round was fair.
        
        Args:
            server_seed: Revealed server seed
            client_seed: Client seed used
            nonce: Round number
            claimed_crash: The crash point that occurred
            claimed_hash: The hash shown before the round
        
        Returns:
            True if round is verified as fair, False otherwise
        """
        actual_hash = hashlib.sha256(server_seed.encode()).hexdigest()
        if actual_hash != claimed_hash:
            print(f"❌ Hash mismatch! Server seed was changed after round.")
            return False
        
        calculated_crash = self.calculate_crash_point(server_seed, client_seed, nonce)
        if abs(calculated_crash - claimed_crash) > 0.01:
            print(f"❌ Crash point mismatch! Expected {calculated_crash}x, got {claimed_crash}x")
            return False
        
        print(f"✅ Round verified as fair!")
        return True


def simulate_rounds(num_rounds: int = 100, house_edge: float = 0.03, verbose: bool = False):
    """
    Simulate multiple rounds and show statistics.
    
    Args:
        num_rounds: Number of rounds to simulate
        house_edge: House edge percentage
        verbose: Show each round's details
    """
    rng = AviatorRNG(house_edge=house_edge)
    rng.set_client_seed("educational_simulation")
    
    crash_points = []
    
    print(f"\n{'='*60}")
    print(f"Simulating {num_rounds} Aviator rounds with {house_edge*100}% house edge")
    print(f"{'='*60}\n")
    
    for i in range(num_rounds):
        round_data = rng.generate_round()
        crash_points.append(round_data['crash_point'])
        
        if verbose:
            print(f"Round {round_data['nonce']}:")
            print(f"  Server Seed Hash: {round_data['server_seed_hash'][:16]}...")
            print(f"  Crash Point: {round_data['crash_point']}x")
            print()
    
    analyze_results(crash_points, house_edge)


def analyze_results(crash_points: list, house_edge: float):
    """
    Analyze and display statistics from simulated rounds.
    
    Args:
        crash_points: List of crash points
        house_edge: House edge used
    """
    import statistics
    
    total_rounds = len(crash_points)
    
    ranges = {
        '1.00x - 1.50x': (1.00, 1.50),
        '1.50x - 2.00x': (1.50, 2.00),
        '2.00x - 5.00x': (2.00, 5.00),
        '5.00x - 10.00x': (5.00, 10.00),
        '10.00x - 50.00x': (10.00, 50.00),
        '50.00x+': (50.00, float('inf'))
    }
    
    range_counts = {k: 0 for k in ranges}
    for cp in crash_points:
        for range_name, (min_val, max_val) in ranges.items():
            if min_val <= cp < max_val:
                range_counts[range_name] += 1
                break
    
    print(f"\n{'='*60}")
    print("SIMULATION RESULTS")
    print(f"{'='*60}\n")
    
    print(f"Total Rounds: {total_rounds}")
    print(f"House Edge: {house_edge*100}%")
    print(f"Expected RTP: {(1-house_edge)*100:.2f}%\n")
    
    print(f"Minimum Crash: {min(crash_points):.2f}x")
    print(f"Maximum Crash: {max(crash_points):.2f}x")
    print(f"Mean Crash: {statistics.mean(crash_points):.2f}x")
    print(f"Median Crash: {statistics.median(crash_points):.2f}x")
    
    if len(crash_points) > 1:
        print(f"Std Deviation: {statistics.stdev(crash_points):.2f}x\n")
    
    print("Distribution by Range:")
    print(f"{'Range':<20} {'Count':>10} {'Percentage':>12} {'Bar':>20}")
    print("-" * 65)
    
    for range_name, count in range_counts.items():
        percentage = (count / total_rounds) * 100
        bar_length = int(percentage / 2)
        bar = '█' * bar_length
        print(f"{range_name:<20} {count:>10} {percentage:>11.2f}% {bar}")
    
    print(f"\n{'='*60}")
    
    theoretical_rtp = (1 - house_edge) * 100
    print(f"\nTheoretical RTP: {theoretical_rtp:.2f}%")
    print(f"This means for every $100 wagered, expect to get back ${theoretical_rtp:.2f} on average.")
    print(f"The house keeps ${house_edge*100:.2f} per $100 wagered.\n")


def demo_verification():
    """Demonstrate the verification process."""
    print("\n" + "="*60)
    print("PROVABLY FAIR VERIFICATION DEMO")
    print("="*60 + "\n")
    
    rng = AviatorRNG()
    rng.set_client_seed("demo_player_seed")
    
    print("BEFORE THE ROUND:")
    print("-" * 60)
    server_seed, server_hash = rng.generate_server_seed()
    print(f"Server Seed Hash (public): {server_hash}")
    print(f"Client Seed (your choice): {rng.client_seed}")
    print(f"Nonce (round number): {rng.nonce}")
    print(f"\nServer seed is HIDDEN at this point!")
    
    round_data = rng.generate_round()
    
    print(f"\nTHE ROUND HAPPENS:")
    print("-" * 60)
    print(f"✈️  Plane crashed at: {round_data['crash_point']}x")
    
    print(f"\nAFTER THE ROUND:")
    print("-" * 60)
    print(f"Server Seed (now revealed): {round_data['server_seed']}")
    
    print(f"\nVERIFICATION:")
    print("-" * 60)
    is_fair = rng.verify_round(
        round_data['server_seed'],
        round_data['client_seed'],
        round_data['nonce'],
        round_data['crash_point'],
        round_data['server_seed_hash']
    )
    
    print(f"\nYou can verify this yourself:")
    print(f"1. Take server seed: {round_data['server_seed'][:32]}...")
    print(f"2. Take client seed: {round_data['client_seed']}")
    print(f"3. Take nonce: {round_data['nonce']}")
    print(f"4. Run the algorithm")
    print(f"5. Result should be: {round_data['crash_point']}x")
    print("\n" + "="*60 + "\n")


def main():
    """Main entry point for the RNG simulator."""
    parser = argparse.ArgumentParser(
        description='Aviator RNG Simulator - Educational Purpose Only'
    )
    parser.add_argument(
        '-r', '--rounds',
        type=int,
        default=100,
        help='Number of rounds to simulate (default: 100)'
    )
    parser.add_argument(
        '-e', '--edge',
        type=float,
        default=0.03,
        help='House edge as decimal (default: 0.03 for 3%%)'
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Show details for each round'
    )
    parser.add_argument(
        '-d', '--demo',
        action='store_true',
        help='Run verification demo'
    )
    
    args = parser.parse_args()
    
    if args.demo:
        demo_verification()
    
    simulate_rounds(args.rounds, args.edge, args.verbose)


if __name__ == '__main__':
    main()
