"""
Question 2: Dice Game Simulation
Models a multi-round dice game for 7 teams of 5 players each.

Game Rules:
- Part 1: Each player rolls a standard die (1-6) six times
- Based on Part 1 total, player gets a specific 4-sided die for Part 2:
  * Total < 15: Die with faces 1, 2, 3, 4
  * Total 15-21: Die with faces 2, 3, 4, 5
  * Total > 21: Die with faces 3, 4, 5, 6
- Part 2: Each player rolls their assigned die four times
- Total: 10 rolls per player (6 + 4)

Data Structure: 3D array with shape (7 teams, 5 players, 10 rolls)
"""

import numpy as np


# Game constants
NUM_TEAMS = 7
NUM_PLAYERS = 5
ROLLS_PART1 = 6
ROLLS_PART2 = 4
TOTAL_ROLLS = ROLLS_PART1 + ROLLS_PART2


def simulate_player_rolls():
    """
    Simulate dice rolls for a single player.
    
    Returns:
        1D array of 10 dice roll values
    """
    # Part 1: Roll standard die (1-6) six times
    part1_rolls = np.random.randint(1, 7, size=ROLLS_PART1)
    part1_total = np.sum(part1_rolls)
    
    # Determine Part 2 die based on Part 1 total
    if part1_total < 15:
        die_faces = np.array([1, 2, 3, 4])
    elif part1_total <= 21:
        die_faces = np.array([2, 3, 4, 5])
    else:
        die_faces = np.array([3, 4, 5, 6])
    
    # Part 2: Roll assigned die four times
    part2_rolls = np.random.choice(die_faces, size=ROLLS_PART2)
    
    # Combine all rolls into single 1D array
    all_rolls = np.concatenate([part1_rolls, part2_rolls])
    
    return all_rolls


# ============================================================================
# TASK 1: Build 3D array by combining 1D arrays
# Order: Player 1 Team 1, Player 1 Team 2, ..., Player 5 Team 7
# ============================================================================
def build_array_method1():
    """
    Build the 3D dice array by creating 1D arrays and combining them.
    Creates arrays in the order: Player 1 Team 1, Player 1 Team 2, ..., Player 5 Team 7
    Then combines them into a 3D array.
    
    Returns:
        3D array of shape (7, 5, 10) containing all dice rolls
    """
    print("\n" + "=" * 70)
    print("METHOD 1: Building 3D array by combining 1D arrays")
    print("Order: Player 1 of all teams, then Player 2 of all teams, etc.")
    print("=" * 70)
    
    # Start with empty combined array - will build incrementally
    # Following spec: create 1D arrays for each player, combine progressively
    
    # First, create array for player 1 of team 1
    player1_team1 = simulate_player_rolls()
    print(f"  Created 1D array for Player 1, Team 1: shape {player1_team1.shape}")
    
    # Reshape to start building 3D structure
    combined = player1_team1.reshape(1, 1, TOTAL_ROLLS)
    
    # Add player 1 for teams 2-7
    for team in range(1, NUM_TEAMS):
        player_rolls = simulate_player_rolls()
        player_array = player_rolls.reshape(1, 1, TOTAL_ROLLS)
        combined = np.concatenate([combined, player_array], axis=0)
    
    print(f"  After Player 1 (all teams): shape {combined.shape}")
    
    # Now add players 2-5 for all teams
    for player in range(1, NUM_PLAYERS):
        # Create player data for team 1
        first_team_rolls = simulate_player_rolls().reshape(1, 1, TOTAL_ROLLS)
        player_slice = first_team_rolls
        
        # Add this player for teams 2-7
        for team in range(1, NUM_TEAMS):
            team_rolls = simulate_player_rolls()
            team_array = team_rolls.reshape(1, 1, TOTAL_ROLLS)
            player_slice = np.concatenate([player_slice, team_array], axis=0)
        
        # Concatenate along player axis
        combined = np.concatenate([combined, player_slice], axis=1)
        print(f"  After Player {player + 1} (all teams): shape {combined.shape}")
    
    print(f"\nFinal 3D array shape: {combined.shape}")
    print("(Teams x Players x Rolls)")
    
    return combined


# ============================================================================
# TASK 2: Build 3D array by pre-allocating and filling
# ============================================================================
def build_array_method2():
    """
    Build the 3D dice array by pre-allocating empty array and filling it.
    More memory efficient approach.
    
    Returns:
        3D array of shape (7, 5, 10) containing all dice rolls
    """
    print("\n" + "=" * 70)
    print("METHOD 2: Building 3D array with pre-allocated empty array")
    print("=" * 70)
    
    # Pre-allocate empty array of correct dimensions
    dice_array = np.empty((NUM_TEAMS, NUM_PLAYERS, TOTAL_ROLLS), dtype=np.int32)
    
    # Fill one player at a time (following same logical order as method 1)
    for player in range(NUM_PLAYERS):
        for team in range(NUM_TEAMS):
            dice_array[team, player, :] = simulate_player_rolls()
    
    print(f"Created 3D array with shape: {dice_array.shape}")
    print("(Teams x Players x Rolls)")
    
    return dice_array


def get_valid_player_selection(prompt):
    """
    Get valid team and player selection from user.
    
    Args:
        prompt: Message to display
    
    Returns:
        Tuple of (team_index, player_index)
    """
    while True:
        try:
            print(prompt)
            team_input = input("  Enter team number (1-7): ").strip()
            team = int(team_input)
            if team < 1 or team > 7:
                print("  Invalid team number. Please enter 1-7.")
                continue
            
            player_input = input("  Enter player number (1-5): ").strip()
            player = int(player_input)
            if player < 1 or player > 5:
                print("  Invalid player number. Please enter 1-5.")
                continue
            
            return (team - 1, player - 1)  # Convert to 0-indexed
        except ValueError:
            print("  Please enter valid numbers.")


def display_statistics(dice_array):
    """
    Calculate and display all required statistics from the dice array.
    Uses efficient NumPy operations throughout.
    
    Args:
        dice_array: 3D array of shape (7, 5, 10)
    """
    print("\n" + "=" * 70)
    print("GAME STATISTICS")
    print("=" * 70)
    
    # ========================================================================
    # Total score for each of the 35 players (across all 10 rolls)
    # ========================================================================
    print("\n" + "-" * 70)
    print("1. TOTAL SCORES FOR ALL 35 PLAYERS")
    print("-" * 70)
    
    # Sum across rolls axis (axis=2) to get player totals
    player_totals = np.sum(dice_array, axis=2)  # Shape: (7, 5)
    
    for team in range(NUM_TEAMS):
        team_scores = [f"P{p+1}: {player_totals[team, p]}" for p in range(NUM_PLAYERS)]
        print(f"  Team {team + 1}: {', '.join(team_scores)}")
    
    # Find player(s) with highest score
    max_score = np.max(player_totals)
    max_indices = np.argwhere(player_totals == max_score)
    
    print(f"\n  HIGHEST SCORER(S) with {max_score} points:")
    for idx in max_indices:
        print(f"    Team {idx[0] + 1}, Player {idx[1] + 1}")
    
    # ========================================================================
    # Total score for the two parts separately for 35 players
    # ========================================================================
    print("\n" + "-" * 70)
    print("2. SCORES BY GAME PART (Part 1: Rolls 1-6, Part 2: Rolls 7-10)")
    print("-" * 70)
    
    part1_scores = np.sum(dice_array[:, :, :ROLLS_PART1], axis=2)  # Shape: (7, 5)
    part2_scores = np.sum(dice_array[:, :, ROLLS_PART1:], axis=2)  # Shape: (7, 5)
    
    for team in range(NUM_TEAMS):
        print(f"\n  Team {team + 1}:")
        for player in range(NUM_PLAYERS):
            print(f"    Player {player + 1}: Part 1 = {part1_scores[team, player]:2d}, "
                  f"Part 2 = {part2_scores[team, player]:2d}, "
                  f"Total = {player_totals[team, player]:2d}")
    
    # ========================================================================
    # Mean, standard deviation, and highest for entire game
    # ========================================================================
    print("\n" + "-" * 70)
    print("3. OVERALL GAME STATISTICS (Based on 35 player totals)")
    print("-" * 70)
    
    all_player_totals = player_totals.flatten()  # 1D array of 35 totals
    
    overall_mean = np.mean(all_player_totals)
    overall_std = np.std(all_player_totals)
    overall_max = np.max(all_player_totals)
    
    print(f"  Mean score: {overall_mean:.2f}")
    print(f"  Standard deviation: {overall_std:.2f}")
    print(f"  Highest score: {overall_max}")
    
    # ========================================================================
    # Mean and standard deviation for the two parts
    # ========================================================================
    print("\n" + "-" * 70)
    print("4. STATISTICS BY GAME PART")
    print("-" * 70)
    
    part1_totals = part1_scores.flatten()
    part2_totals = part2_scores.flatten()
    
    print(f"  Part 1 (6 rolls with standard die):")
    print(f"    Mean: {np.mean(part1_totals):.2f}")
    print(f"    Standard deviation: {np.std(part1_totals):.2f}")
    
    print(f"  Part 2 (4 rolls with assigned die):")
    print(f"    Mean: {np.mean(part2_totals):.2f}")
    print(f"    Standard deviation: {np.std(part2_totals):.2f}")
    
    # ========================================================================
    # Team statistics
    # ========================================================================
    print("\n" + "-" * 70)
    print("5. TEAM STATISTICS")
    print("-" * 70)
    
    team_totals = np.sum(player_totals, axis=1)  # Sum players within each team
    team_max_player = np.max(player_totals, axis=1)  # Best player per team
    
    for team in range(NUM_TEAMS):
        print(f"  Team {team + 1}: Total = {team_totals[team]}, "
              f"Highest individual player = {team_max_player[team]}")
    
    winning_team = np.argmax(team_totals) + 1
    winning_score = np.max(team_totals)
    print(f"\n  WINNING TEAM: Team {winning_team} with {winning_score} points!")
    
    # ========================================================================
    # Mean and standard deviation for each of 10 rolls
    # ========================================================================
    print("\n" + "-" * 70)
    print("6. STATISTICS BY ROLL NUMBER (across all 35 players)")
    print("-" * 70)
    
    # Reshape to (35 players, 10 rolls) for easier computation
    reshaped = dice_array.reshape(-1, TOTAL_ROLLS)
    
    roll_means = np.mean(reshaped, axis=0)  # Mean of each roll across all players
    roll_stds = np.std(reshaped, axis=0)    # Std dev of each roll
    
    print(f"  {'Roll':<6} {'Mean':>8} {'Std Dev':>10}")
    print(f"  {'-' * 6} {'-' * 8} {'-' * 10}")
    for roll in range(TOTAL_ROLLS):
        part_label = "(Part 1)" if roll < ROLLS_PART1 else "(Part 2)"
        print(f"  Roll {roll + 1:<2} {roll_means[roll]:>8.2f} {roll_stds[roll]:>10.2f}  {part_label}")
    
    return player_totals, part1_scores, part2_scores


def calculate_winners(dice_array):
    """
    Calculate winners array for each round within matching player positions.
    For each roll, players at the same position across teams compete.
    Uses fully vectorized NumPy operations (no loops).
    
    Args:
        dice_array: 3D array of shape (7, 5, 10)
    
    Returns:
        3D array of same shape with 1 for winners, 0 for losers
    """
    print("\n" + "=" * 70)
    print("COMPETITION RESULTS (Winners per round by player position)")
    print("=" * 70)
    
    # Efficient vectorized winner calculation
    # For each (player, roll) combination, find max across teams
    # dice_array shape: (7 teams, 5 players, 10 rolls)
    
    # Get max score for each player position and roll across all teams
    # keepdims=True preserves dimensions for broadcasting
    max_scores = np.max(dice_array, axis=0, keepdims=True)  # Shape: (1, 5, 10)
    
    # Winners are where score equals max score (handles ties automatically)
    winners = (dice_array == max_scores).astype(np.int32)  # Shape: (7, 5, 10)
    
    # ========================================================================
    # Total winner points for each player
    # ========================================================================
    print("\n" + "-" * 70)
    print("WINNER POINTS - Total for each player across all 10 rounds")
    print("-" * 70)
    
    winner_totals = np.sum(winners, axis=2)  # Shape: (7, 5)
    
    for team in range(NUM_TEAMS):
        team_scores = [f"P{p+1}: {winner_totals[team, p]}" for p in range(NUM_PLAYERS)]
        print(f"  Team {team + 1}: {', '.join(team_scores)}")
    
    # ========================================================================
    # Total winner points for each team
    # ========================================================================
    print("\n" + "-" * 70)
    print("WINNER POINTS - Total for each team")
    print("-" * 70)
    
    team_winner_totals = np.sum(winner_totals, axis=1)  # Shape: (7,)
    
    for team in range(NUM_TEAMS):
        print(f"  Team {team + 1}: {team_winner_totals[team]} winner points")
    
    best_team = np.argmax(team_winner_totals) + 1
    print(f"\n  BEST PERFORMING TEAM: Team {best_team} with {np.max(team_winner_totals)} winner points!")
    
    return winners


def compare_players(dice_array, part1_scores, part2_scores, player_totals):
    """
    Allow user to compare two players of their choice.
    
    Args:
        dice_array: 3D array of shape (7, 5, 10)
        part1_scores: Part 1 scores array
        part2_scores: Part 2 scores array
        player_totals: Total scores array
    """
    print("\n" + "=" * 70)
    print("PLAYER COMPARISON")
    print("=" * 70)
    
    while True:
        print("\nSelect two players to compare:")
        
        print("\nPlayer 1:")
        team1, player1 = get_valid_player_selection("First player")
        
        print("\nPlayer 2:")
        team2, player2 = get_valid_player_selection("Second player")
        
        # Get rolls for both players
        rolls1 = dice_array[team1, player1, :]
        rolls2 = dice_array[team2, player2, :]
        
        # Display comparison
        print("\n" + "-" * 70)
        print(f"COMPARISON: Team {team1+1} Player {player1+1} vs Team {team2+1} Player {player2+1}")
        print("-" * 70)
        
        print(f"\n  {'Roll':<8} {'T{} P{}'.format(team1+1, player1+1):>12} {'T{} P{}'.format(team2+1, player2+1):>12}")
        print(f"  {'-' * 8} {'-' * 12} {'-' * 12}")
        
        for roll in range(TOTAL_ROLLS):
            part_label = " (P1)" if roll < ROLLS_PART1 else " (P2)"
            print(f"  Roll {roll + 1:<2}{part_label:<4} {rolls1[roll]:>12} {rolls2[roll]:>12}")
        
        print(f"  {'-' * 8} {'-' * 12} {'-' * 12}")
        print(f"  {'Part 1 Total':<12} {part1_scores[team1, player1]:>12} {part1_scores[team2, player2]:>12}")
        print(f"  {'Part 2 Total':<12} {part2_scores[team1, player1]:>12} {part2_scores[team2, player2]:>12}")
        print(f"  {'GRAND TOTAL':<12} {player_totals[team1, player1]:>12} {player_totals[team2, player2]:>12}")
        
        # Determine winner
        total1 = player_totals[team1, player1]
        total2 = player_totals[team2, player2]
        
        if total1 > total2:
            print(f"\n  Winner: Team {team1+1} Player {player1+1} by {total1 - total2} points!")
        elif total2 > total1:
            print(f"\n  Winner: Team {team2+1} Player {player2+1} by {total2 - total1} points!")
        else:
            print(f"\n  Result: TIE! Both players scored {total1} points.")
        
        # Ask to compare again
        while True:
            again = input("\nCompare another pair? (yes/no): ").strip().lower()
            if again in ['yes', 'y']:
                break
            elif again in ['no', 'n']:
                return
            print("Please enter 'yes' or 'no'.")


def main():
    """Main program function."""
    print("\n" + "=" * 70)
    print("DICE GAME SIMULATION")
    print(f"7 Teams x 5 Players = 35 Total Players")
    print(f"Each player: 6 rolls (Part 1) + 4 rolls (Part 2) = 10 rolls")
    print("=" * 70)
    
    # Set random seed for reproducibility (comment out for true randomness)
    # np.random.seed(42)
    
    # ========================================================================
    # TASK 1 & 2: Build the dice array using one of two methods
    # Comment out one method to use the other
    # The final array variable 'dice_array' is the same regardless of method
    # ========================================================================
    
    # METHOD 1: Build by combining 1D arrays (uncomment to use)
    # dice_array = build_array_method1()
    
    # METHOD 2: Pre-allocate and fill (more efficient)
    dice_array = build_array_method2()
    
    # ========================================================================
    # Display all statistics
    # ========================================================================
    player_totals, part1_scores, part2_scores = display_statistics(dice_array)
    
    # ========================================================================
    # Calculate and display winners (using efficient vectorized NumPy)
    # ========================================================================
    winners = calculate_winners(dice_array)
    
    # ========================================================================
    # Player comparison feature
    # ========================================================================
    while True:
        compare = input("\nWould you like to compare two players? (yes/no): ").strip().lower()
        if compare in ['yes', 'y']:
            compare_players(dice_array, part1_scores, part2_scores, player_totals)
            break
        elif compare in ['no', 'n']:
            break
        print("Please enter 'yes' or 'no'.")
    
    print("\n" + "=" * 70)
    print("Thank you for using the Dice Game Simulation!")
    print("=" * 70)


if __name__ == "__main__":
    main()
