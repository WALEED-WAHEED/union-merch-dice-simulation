# Python, R and Databases – Individual Coursework

## Overview

This repository contains solutions for Units 1-3 coursework, implementing two programming questions using Python with NumPy and Pandas.

## Requirements

Install dependencies:
```bash
pip install numpy pandas
```

Or using the requirements file:
```bash
pip install -r requirements.txt
```

---

## Question 1: Student Merchandise Survey (40%)

Three implementations of the same program that records student opinions on Student Union merchandise (hoody, T-shirt, tote bag) and queries students meeting specific criteria.

### Files

| File | Implementation | Description |
|------|----------------|-------------|
| `question1a_sets.py` | Sets & Lists | Uses Python sets for data storage and set operations for queries |
| `question1b_numpy.py` | NumPy 1D Arrays | Uses only 1D ndarrays, no loops for array operations, no set arithmetic |
| `question1c_pandas.py` | Pandas DataFrame | Uses a single DataFrame for all data operations |

### Running

```bash
python question1a_sets.py
python question1b_numpy.py
python question1c_pandas.py
```

### Features

- Data entry with validation (names, preferences)
- Duplicate name prevention
- Flexible criteria specification (like/dislike/skip for each item)
- Results displayed alphabetically
- Multiple queries supported

---

## Question 2: Dice Game Simulation (60%)

Simulates a dice game for 7 teams of 5 players each.

### File

- `question2_dice_game.py`

### Game Rules

1. **Part 1**: Each player rolls a standard die (1-6) six times
2. **Die Assignment**: Based on Part 1 total:
   - Total < 15: Die with faces 1, 2, 3, 4
   - Total 15-21: Die with faces 2, 3, 4, 5
   - Total > 21: Die with faces 3, 4, 5, 6
3. **Part 2**: Each player rolls their assigned die four times
4. **Competition**: Players at same positions compete across teams

### Running

```bash
python question2_dice_game.py
```

### Features

- **Two methods for building the 3D array** (comment out one to use the other):
  - Method 1: Creates 1D arrays per player, combines them progressively
  - Method 2: Pre-allocates empty 3D array, fills in-place
- **Comprehensive statistics** (all using efficient NumPy operations):
  - Total scores for all 35 players + highest scorer(s)
  - Scores by game part (Part 1 and Part 2)
  - Overall mean, standard deviation, highest score
  - Statistics by game part
  - Team totals and highest individual players
  - Statistics by roll number (10 means, 10 standard deviations)
- **Winner calculation** using fully vectorized NumPy (no loops)
- **Player comparison** feature

### Data Structure

```
3D Array: (7 teams, 5 players, 10 rolls)
- Axis 0: Teams (0-6)
- Axis 1: Players (0-4)
- Axis 2: Rolls (0-9, where 0-5 are Part 1, 6-9 are Part 2)
```

---

## Testing Guide

### Testing Question 1 (All three versions)

**Step 1: Enter sample data**
```
Enter student name: Alice
  Hoody - like or dislike? like
  T-shirt - like or dislike? like
  Tote bag - like or dislike? dislike

Enter student name: Bob
  Hoody - like or dislike? dislike
  T-shirt - like or dislike? like
  Tote bag - like or dislike? like

Enter student name: Charlie
  Hoody - like or dislike? like
  T-shirt - like or dislike? like
  Tote bag - like or dislike? like

Enter student name: Diana
  Hoody - like or dislike? like
  T-shirt - like or dislike? dislike
  Tote bag - like or dislike? like

Enter student name: done
```

**Step 2: Test queries**

| Query | Expected Result |
|-------|-----------------|
| T-shirt: like, others: skip | Alice, Bob, Charlie |
| T-shirt: like, Tote bag: like | Bob, Charlie |
| T-shirt: like, Hoody: like, Tote bag: dislike | Alice |
| All skip (no criteria) | Alice, Bob, Charlie, Diana |

**Step 3: Test input validation**
- Try entering empty name → should reject
- Try entering numbers in name → should reject
- Try entering duplicate name → should reject
- Try entering invalid preference (e.g., "maybe") → should reject

### Testing Question 2

**Step 1: Run the program**
```bash
python question2_dice_game.py
```

**Step 2: Verify statistics output**
The program automatically displays:
1. Total scores for all 35 players
2. Part 1 and Part 2 scores separately
3. Overall mean, standard deviation, highest score
4. Statistics by game part
5. Team statistics with winning team
6. Statistics by roll number
7. Winner points for competition

**Step 3: Test player comparison**
- Enter `yes` when prompted to compare players
- Enter Team 1, Player 1 vs Team 2, Player 1
- Verify all 10 rolls are displayed
- Verify Part 1 total, Part 2 total, and Grand Total are shown
- Compare another pair or exit

**Step 4: Test input validation**
- Try entering team 0 or 8 → should reject
- Try entering player 0 or 6 → should reject
- Try entering non-numeric input → should reject

**Step 5: Test both array building methods**
- Comment out Method 2, uncomment Method 1 in `main()`
- Run again and verify same functionality
- Both methods should produce valid results

### Verification Checklist

#### Question 1
- [ ] All three versions have identical user experience
- [ ] Names are displayed in alphabetical order
- [ ] Duplicate names are prevented
- [ ] Invalid inputs are handled gracefully
- [ ] Output format matches: "The students who meet the criteria [criteria] are: names"

#### Question 2
- [ ] 3D array created with shape (7, 5, 10)
- [ ] Part 1 scores reasonable (6 rolls of 1-6, range ~6-36)
- [ ] Part 2 scores reasonable (4 rolls of 4-sided die, range ~4-24)
- [ ] Total scores reasonable (range ~10-60)
- [ ] All statistics calculated and displayed clearly
- [ ] Winner calculation works (ties handled correctly)
- [ ] Player comparison shows all required information

---

## Code Quality

- Robust input validation
- Clear user prompts and instructions
- Well-formatted output
- Sensible variable names
- Comprehensive comments
- Modular function design
- Efficient NumPy operations (no unnecessary loops)
