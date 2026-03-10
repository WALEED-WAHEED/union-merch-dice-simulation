"""
Question 1b: Student Merchandise Survey
Using only 1D NumPy arrays - NO loops, NO set operations (like np.union1d).

This program records student opinions on Student Union merchandise (hoody, T-shirt, tote bag)
and allows querying students who meet specific like/dislike criteria.

CONSTRAINTS:
- Only 1D ndarrays allowed
- No loops for array operations (loops only for user input)
- No set arithmetic functions (np.union1d, np.intersect1d, etc.)
"""

import numpy as np


def get_valid_input(prompt, valid_options):
    """
    Get validated input from user.
    
    Args:
        prompt: The message to display to the user
        valid_options: List of acceptable inputs (case-insensitive)
    
    Returns:
        The validated input in lowercase
    """
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in [opt.lower() for opt in valid_options]:
            return user_input
        print(f"Invalid input. Please enter one of: {', '.join(valid_options)}")


def get_student_name(existing_names):
    """
    Get a valid student name from user.
    
    Args:
        existing_names: 1D array of names already recorded
    
    Returns:
        Valid student name or None if user wants to stop
    """
    while True:
        name = input("\nEnter student name (or 'done' to finish): ").strip()
        if name.lower() == 'done':
            return None
        if not name:
            print("Name cannot be empty. Please try again.")
            continue
        if not name.replace(" ", "").isalpha():
            print("Name should only contain letters and spaces. Please try again.")
            continue
        # Check if name already exists using numpy comparison
        if existing_names.size > 0:
            name_exists = np.any(np.char.lower(existing_names) == name.lower())
            if name_exists:
                print(f"'{name}' has already been recorded. Please enter a different name.")
                continue
        return name


def collect_data():
    """
    Collect student merchandise preferences.
    
    Returns:
        Dictionary containing 1D arrays for names and preference flags
    """
    # Initialize empty 1D arrays
    names = np.array([], dtype='U100')  # Student names
    hoody_pref = np.array([], dtype=np.int8)  # 1 = like, 0 = dislike
    tshirt_pref = np.array([], dtype=np.int8)
    totebag_pref = np.array([], dtype=np.int8)
    
    print("=" * 60)
    print("STUDENT UNION MERCHANDISE SURVEY")
    print("=" * 60)
    print("\nRecord student opinions on merchandise.")
    print("For each item, enter 'like' or 'dislike'.")
    print("Enter 'done' when finished collecting data.\n")
    
    while True:
        name = get_student_name(names)
        if name is None:
            break
        
        print(f"\nRecording preferences for {name}:")
        
        # Hoody preference
        pref = get_valid_input("  Hoody - like or dislike? ", ['like', 'dislike'])
        hoody_val = np.int8(1) if pref == 'like' else np.int8(0)
        
        # T-shirt preference
        pref = get_valid_input("  T-shirt - like or dislike? ", ['like', 'dislike'])
        tshirt_val = np.int8(1) if pref == 'like' else np.int8(0)
        
        # Tote bag preference
        pref = get_valid_input("  Tote bag - like or dislike? ", ['like', 'dislike'])
        totebag_val = np.int8(1) if pref == 'like' else np.int8(0)
        
        # Append to arrays using np.append (creates new arrays, no loops)
        names = np.append(names, name)
        hoody_pref = np.append(hoody_pref, hoody_val)
        tshirt_pref = np.append(tshirt_pref, tshirt_val)
        totebag_pref = np.append(totebag_pref, totebag_val)
        
        print(f"  Preferences for {name} recorded successfully!")
    
    return {
        'names': names,
        'hoody': hoody_pref,
        'tshirt': tshirt_pref,
        'totebag': totebag_pref
    }


def build_criteria_description(criteria):
    """
    Build a human-readable description of the criteria.
    
    Args:
        criteria: Dictionary with item names as keys and 1/0/None as values
    
    Returns:
        String description of the criteria
    """
    parts = []
    item_names = {'hoody': 'Hoody', 'tshirt': 'T-shirt', 'totebag': 'Tote bag'}
    
    for item, pref in criteria.items():
        if pref is not None:
            action = "like" if pref == 1 else "dislike"
            parts.append(f"{action} the {item_names[item]}")
    
    if not parts:
        return "no specific criteria"
    
    if len(parts) == 1:
        return parts[0]
    elif len(parts) == 2:
        return f"{parts[0]} AND {parts[1]}"
    else:
        return f"{parts[0]}, {parts[1]} AND {parts[2]}"


def get_criteria():
    """
    Get search criteria from user.
    
    Returns:
        Dictionary with criteria for each item (None means don't care, 1 = like, 0 = dislike)
    """
    print("\n" + "=" * 60)
    print("SPECIFY SEARCH CRITERIA")
    print("=" * 60)
    print("\nFor each item, specify if students should 'like', 'dislike',")
    print("or press Enter to skip (don't care about this item).\n")
    
    criteria = {}
    
    # Hoody criteria
    while True:
        pref = input("Hoody preference (like/dislike/skip): ").strip().lower()
        if pref == 'like':
            criteria['hoody'] = 1
            break
        elif pref == 'dislike':
            criteria['hoody'] = 0
            break
        elif pref in ['skip', '']:
            criteria['hoody'] = None
            break
        print("Please enter 'like', 'dislike', or press Enter to skip.")
    
    # T-shirt criteria
    while True:
        pref = input("T-shirt preference (like/dislike/skip): ").strip().lower()
        if pref == 'like':
            criteria['tshirt'] = 1
            break
        elif pref == 'dislike':
            criteria['tshirt'] = 0
            break
        elif pref in ['skip', '']:
            criteria['tshirt'] = None
            break
        print("Please enter 'like', 'dislike', or press Enter to skip.")
    
    # Tote bag criteria
    while True:
        pref = input("Tote bag preference (like/dislike/skip): ").strip().lower()
        if pref == 'like':
            criteria['totebag'] = 1
            break
        elif pref == 'dislike':
            criteria['totebag'] = 0
            break
        elif pref in ['skip', '']:
            criteria['totebag'] = None
            break
        print("Please enter 'like', 'dislike', or press Enter to skip.")
    
    return criteria


def find_matching_students(data, criteria):
    """
    Find students matching the specified criteria using NumPy boolean operations.
    NO loops, NO set operations - only vectorized array operations.
    
    Args:
        data: Dictionary containing 1D arrays
        criteria: Dictionary with item preferences
    
    Returns:
        1D array of matching student names, sorted alphabetically
    """
    # Start with all True (all students match initially)
    matches = np.ones(data['names'].size, dtype=bool)
    
    # Apply criteria using element-wise boolean operations (no loops)
    # Using multiplication of boolean arrays acts as logical AND
    if criteria['hoody'] is not None:
        matches = matches & (data['hoody'] == criteria['hoody'])
    
    if criteria['tshirt'] is not None:
        matches = matches & (data['tshirt'] == criteria['tshirt'])
    
    if criteria['totebag'] is not None:
        matches = matches & (data['totebag'] == criteria['totebag'])
    
    # Get matching names using boolean indexing (no loops)
    matching_names = data['names'][matches]
    
    # Sort alphabetically using np.sort (no loops)
    sorted_names = np.sort(matching_names)
    
    return sorted_names


def display_results(criteria, matching_students):
    """
    Display the search results in the required format.
    
    Args:
        criteria: The search criteria used
        matching_students: 1D array of matching student names
    """
    criteria_desc = build_criteria_description(criteria)
    
    print("\n" + "=" * 60)
    print("SEARCH RESULTS")
    print("=" * 60)
    
    if matching_students.size > 0:
        # Join names using numpy string operations
        names_str = ", ".join(matching_students)
        print(f"\nThe students who meet the criteria [{criteria_desc}] are: {names_str}")
    else:
        print(f"\nThe students who meet the criteria [{criteria_desc}] are: None found")


def main():
    """Main program function."""
    print("\n" + "=" * 60)
    print("STUDENT UNION MERCHANDISE SURVEY SYSTEM")
    print("Version 1b: Using NumPy 1D Arrays Only")
    print("=" * 60)
    
    # Collect student data
    data = collect_data()
    
    if data['names'].size == 0:
        print("\nNo student data was collected. Exiting program.")
        return
    
    print(f"\nData collection complete. {data['names'].size} student(s) recorded.")
    
    # Allow multiple queries
    while True:
        criteria = get_criteria()
        
        # Check if any criteria was specified
        if all(v is None for v in criteria.values()):
            print("\nNo criteria specified. Showing all students:")
            matching = np.sort(data['names'])
            display_results(criteria, matching)
        else:
            matching = find_matching_students(data, criteria)
            display_results(criteria, matching)
        
        # Ask if user wants to search again
        while True:
            again = input("\nWould you like to search with different criteria? (yes/no): ").strip().lower()
            if again in ['yes', 'y']:
                break
            elif again in ['no', 'n']:
                print("\nThank you for using the Student Union Merchandise Survey System!")
                return
            print("Please enter 'yes' or 'no'.")


if __name__ == "__main__":
    main()
