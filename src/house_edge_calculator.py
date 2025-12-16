#!/usr/bin/env python3
"""
House Edge Calculator for Aviator
Calculates and explains house edge impact on player returns.
Educational purpose only.
"""

import argparse
from typing import List, Tuple
import sys


class HouseEdgeCalculator:
    """Calculate and analyze house edge effects."""
    
    def __init__(self, house_edge: float = 0.03):
        """
        Initialize calculator.
        
        Args:
            house_edge: House edge as decimal (0.03 = 3%)
        """
        self.house_edge = house_edge
        self.rtp = 1 - house_edge
    
    def calculate_expected_value(self, bet_amount: float, cashout_multiplier: float) -> float:
        """
        Calculate expected value of a bet at a specific cashout multiplier.
        
        Args:
            bet_amount: Amount wagered
            cashout_multiplier: Target cashout multiplier (e.g., 2.0 for 2.00x)
        
        Returns:
            Expected value (negative = expected loss)
        """
        probability_of_reaching = 1 / cashout_multiplier * self.rtp
        
        expected_return = probability_of_reaching * (bet_amount * cashout_multiplier)
        expected_value = expected_return - bet_amount
        
        return expected_value
    
    def calculate_win_probability(self, target_multiplier: float) -> float:
        """
        Calculate probability of reaching a target multiplier.
        
        Args:
            target_multiplier: Target multiplier (e.g., 2.0)
        
        Returns:
            Probability as decimal (0-1)
        """
        return (1 / target_multiplier) * self.rtp
    
    def long_term_return(self, total_wagered: float) -> Tuple[float, float]:
        """
        Calculate expected long-term returns.
        
        Args:
            total_wagered: Total amount wagered over time
        
        Returns:
            Tuple of (expected_return, expected_loss)
        """
        expected_return = total_wagered * self.rtp
        expected_loss = total_wagered * self.house_edge
        return expected_return, expected_loss
    
    def breakeven_analysis(self, bet_amount: float, multiplier: float, 
                          num_attempts: int) -> dict:
        """
        Analyze if a strategy can break even.
        
        Args:
            bet_amount: Bet per round
            multiplier: Target multiplier
            num_attempts: Number of rounds
        
        Returns:
            Dictionary with analysis results
        """
        win_prob = self.calculate_win_probability(multiplier)
        expected_wins = num_attempts * win_prob
        expected_losses = num_attempts * (1 - win_prob)
        
        total_wagered = bet_amount * num_attempts
        total_won = expected_wins * bet_amount * multiplier
        total_lost = expected_losses * bet_amount
        
        net_result = total_won - total_wagered
        
        return {
            'total_wagered': total_wagered,
            'total_won': total_won,
            'net_result': net_result,
            'expected_wins': expected_wins,
            'expected_losses': expected_losses,
            'win_probability': win_prob
        }
    
    def compare_strategies(self, bet_amount: float, strategies: List[Tuple[str, float]]):
        """
        Compare different cashout strategies.
        
        Args:
            bet_amount: Bet amount per round
            strategies: List of (name, multiplier) tuples
        """
        print(f"\n{'='*70}")
        print("STRATEGY COMPARISON")
        print(f"{'='*70}\n")
        print(f"Bet Amount: ${bet_amount:.2f}")
        print(f"House Edge: {self.house_edge*100}%")
        print(f"RTP: {self.rtp*100:.2f}%\n")
        
        print(f"{'Strategy':<20} {'Win Prob':>12} {'Expected Win':>15} {'EV per Bet':>15}")
        print("-" * 70)
        
        for name, multiplier in strategies:
            win_prob = self.calculate_win_probability(multiplier)
            expected_win = win_prob * bet_amount * multiplier
            ev = self.calculate_expected_value(bet_amount, multiplier)
            
            print(f"{name:<20} {win_prob*100:>11.2f}% ${expected_win:>13.2f} "
                  f"${ev:>14.2f}")
        
        print("\n" + "="*70)
        print("All strategies have negative EV due to house edge.")
        print("="*70 + "\n")


def simulate_session(initial_bankroll: float, bet_amount: float, 
                     target_multiplier: float, max_rounds: int, 
                     house_edge: float = 0.03):
    """
    Simulate a gaming session to show house edge impact.
    
    Args:
        initial_bankroll: Starting amount
        bet_amount: Bet per round
        target_multiplier: Cashout target
        max_rounds: Maximum rounds to play
        house_edge: House edge percentage
    """
    import random
    
    calc = HouseEdgeCalculator(house_edge)
    win_prob = calc.calculate_win_probability(target_multiplier)
    
    bankroll = initial_bankroll
    rounds_played = 0
    wins = 0
    losses = 0
    
    print(f"\n{'='*60}")
    print("SESSION SIMULATION")
    print(f"{'='*60}\n")
    print(f"Initial Bankroll: ${initial_bankroll:.2f}")
    print(f"Bet Amount: ${bet_amount:.2f}")
    print(f"Target Multiplier: {target_multiplier}x")
    print(f"Win Probability: {win_prob*100:.2f}%")
    print(f"House Edge: {house_edge*100}%\n")
    
    while bankroll >= bet_amount and rounds_played < max_rounds:
        rounds_played += 1
        bankroll -= bet_amount
        
        if random.random() < win_prob:
            winnings = bet_amount * target_multiplier
            bankroll += winnings
            wins += 1
        else:
            losses += 1
        
        if rounds_played % 100 == 0 or rounds_played == max_rounds:
            print(f"Round {rounds_played:4d}: Bankroll = ${bankroll:8.2f} | "
                  f"W/L: {wins}/{losses}")
    
    total_wagered = rounds_played * bet_amount
    net_result = bankroll - initial_bankroll
    actual_rtp = ((total_wagered + net_result) / total_wagered) * 100 if total_wagered > 0 else 0
    
    print(f"\n{'='*60}")
    print("SESSION RESULTS")
    print(f"{'='*60}\n")
    print(f"Rounds Played: {rounds_played}")
    print(f"Wins / Losses: {wins} / {losses}")
    print(f"Win Rate: {(wins/rounds_played)*100:.2f}%")
    print(f"Total Wagered: ${total_wagered:.2f}")
    print(f"Final Bankroll: ${bankroll:.2f}")
    print(f"Net Result: ${net_result:.2f}")
    print(f"Actual RTP: {actual_rtp:.2f}%")
    print(f"Expected RTP: {calc.rtp*100:.2f}%")
    
    if net_result < 0:
        print(f"\n❌ Lost ${abs(net_result):.2f} ({abs(net_result/initial_bankroll)*100:.1f}% of initial bankroll)")
    else:
        print(f"\n✅ Won ${net_result:.2f} ({net_result/initial_bankroll*100:.1f}% of initial bankroll)")
    
    print("\nNote: This is ONE simulation. Results vary due to variance.")
    print("Over many sessions, losses will approach the house edge.\n")
    print("="*60 + "\n")


def explain_house_edge():
    """Explain what house edge means in simple terms."""
    print("\n" + "="*70)
    print("WHAT IS HOUSE EDGE?")
    print("="*70 + "\n")
    
    print("House edge is the mathematical advantage that the casino has over players.\n")
    
    print("Example with 3% house edge:")
    print("-" * 70)
    print("• For every $100 wagered, the casino expects to keep $3")
    print("• Players get back $97 on average (this is the RTP - Return to Player)")
    print("• Individual sessions vary, but over thousands of bets, this holds true")
    print("• This is how casinos guarantee profit\n")
    
    print("How it works in Aviator:")
    print("-" * 70)
    print("• The crash point algorithm includes the house edge")
    print("• Crash points are weighted to give casino an edge")
    print("• Lower multipliers occur more often than probability suggests")
    print("• This ensures long-term profit for the casino\n")
    
    print("Why you can't beat it:")
    print("-" * 70)
    print("• No strategy can overcome the mathematical edge")
    print("• Martingale, conservative, aggressive - all lose long-term")
    print("• You might win short-term (variance), but not long-term")
    print("• The house edge applies to EVERY bet you make\n")
    
    print("Visual representation:")
    print("-" * 70)
    print("$100 wagered → Casino keeps $3 → You get back $97")
    print("$100 wagered → Casino keeps $3 → You get back $97")
    print("$100 wagered → Casino keeps $3 → You get back $97")
    print("...")
    print("$10,000 wagered → Casino keeps $300 → You get back $9,700\n")
    
    print("="*70 + "\n")


def show_rtp_comparison():
    """Show RTP comparison across different house edges."""
    print("\n" + "="*70)
    print("RTP COMPARISON")
    print("="*70 + "\n")
    
    house_edges = [0.01, 0.02, 0.03, 0.04, 0.05, 0.10]
    
    print(f"{'House Edge':>12} | {'RTP':>8} | {'Loss per $1000':>16}")
    print("-" * 70)
    
    for edge in house_edges:
        rtp = (1 - edge) * 100
        loss_per_1000 = edge * 1000
        print(f"{edge*100:>11.1f}% | {rtp:>7.2f}% | ${loss_per_1000:>14.2f}")
    
    print("\n" + "="*70)
    print("Lower house edge = Better for players (but still negative)")
    print("Aviator typically has 3-4% house edge")
    print("="*70 + "\n")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Aviator House Edge Calculator - Educational Purpose Only'
    )
    parser.add_argument(
        '-e', '--edge',
        type=float,
        default=0.03,
        help='House edge as decimal (default: 0.03 for 3%%)'
    )
    parser.add_argument(
        '--explain',
        action='store_true',
        help='Explain what house edge means'
    )
    parser.add_argument(
        '--compare',
        action='store_true',
        help='Compare different strategies'
    )
    parser.add_argument(
        '--simulate',
        action='store_true',
        help='Simulate a gaming session'
    )
    parser.add_argument(
        '--rtp',
        action='store_true',
        help='Show RTP comparison'
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help='Run all analyses'
    )
    
    args = parser.parse_args()
    
    if len(sys.argv) == 1 or args.all:
        args.explain = True
        args.compare = True
        args.simulate = True
        args.rtp = True
    
    calc = HouseEdgeCalculator(args.edge)
    
    if args.explain:
        explain_house_edge()
    
    if args.rtp:
        show_rtp_comparison()
    
    if args.compare:
        strategies = [
            ("Very Conservative", 1.20),
            ("Conservative", 1.50),
            ("Moderate", 2.00),
            ("Aggressive", 5.00),
            ("Very Aggressive", 10.00),
            ("Extreme", 50.00)
        ]
        calc.compare_strategies(10.0, strategies)
    
    if args.simulate:
        simulate_session(
            initial_bankroll=1000.0,
            bet_amount=10.0,
            target_multiplier=2.0,
            max_rounds=500,
            house_edge=args.edge
        )


if __name__ == '__main__':
    main()
