"""
Question 1c: Student Merchandise Survey
Using Pandas DataFrame for data storage and manipulation.

This program records student opinions on Student Union merchandise (hoody, T-shirt, tote bag)
and allows querying students who meet specific like/dislike criteria.
"""

import pandas as pd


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


def get_student_name(df):
    """
    Get a valid student name from user.
    
    Args:
        df: DataFrame with existing student records
    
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
        # Check if name already exists in DataFrame
        if not df.empty and name.lower() in df['name'].str.lower().values:
            print(f"'{name}' has already been recorded. Please enter a different name.")
            continue
        return name


def collect_data():
    """
    Collect student merchandise preferences into a Pandas DataFrame.
    
    Returns:
        DataFrame with columns: name, hoody, tshirt, totebag
        Preferences stored as 'like' or 'dislike' strings
    """
    # Initialize empty DataFrame with specified columns
    df = pd.DataFrame(columns=['name', 'hoody', 'tshirt', 'totebag'])
    
    print("=" * 60)
    print("STUDENT UNION MERCHANDISE SURVEY")
    print("=" * 60)
    print("\nRecord student opinions on merchandise.")
    print("For each item, enter 'like' or 'dislike'.")
    print("Enter 'done' when finished collecting data.\n")
    
    while True:
        name = get_student_name(df)
        if name is None:
            break
        
        print(f"\nRecording preferences for {name}:")
        
        # Collect preferences
        hoody_pref = get_valid_input("  Hoody - like or dislike? ", ['like', 'dislike'])
        tshirt_pref = get_valid_input("  T-shirt - like or dislike? ", ['like', 'dislike'])
        totebag_pref = get_valid_input("  Tote bag - like or dislike? ", ['like', 'dislike'])
        
        # Create new row as DataFrame and concatenate
        new_row = pd.DataFrame([{
            'name': name,
            'hoody': hoody_pref,
            'tshirt': tshirt_pref,
            'totebag': totebag_pref
        }])
        df = pd.concat([df, new_row], ignore_index=True)
        
        print(f"  Preferences for {name} recorded successfully!")
    
    return df


def build_criteria_description(criteria):
    """
    Build a human-readable description of the criteria.
    
    Args:
        criteria: Dictionary with item names as keys and 'like'/'dislike'/None as values
    
    Returns:
        String description of the criteria
    """
    parts = []
    item_names = {'hoody': 'Hoody', 'tshirt': 'T-shirt', 'totebag': 'Tote bag'}
    
    for item, pref in criteria.items():
        if pref is not None:
            action = "like" if pref == 'like' else "dislike"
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
        Dictionary with criteria for each item (None means don't care)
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
        if pref in ['like', 'dislike']:
            criteria['hoody'] = pref
            break
        elif pref in ['skip', '']:
            criteria['hoody'] = None
            break
        print("Please enter 'like', 'dislike', or press Enter to skip.")
    
    # T-shirt criteria
    while True:
        pref = input("T-shirt preference (like/dislike/skip): ").strip().lower()
        if pref in ['like', 'dislike']:
            criteria['tshirt'] = pref
            break
        elif pref in ['skip', '']:
            criteria['tshirt'] = None
            break
        print("Please enter 'like', 'dislike', or press Enter to skip.")
    
    # Tote bag criteria
    while True:
        pref = input("Tote bag preference (like/dislike/skip): ").strip().lower()
        if pref in ['like', 'dislike']:
            criteria['totebag'] = pref
            break
        elif pref in ['skip', '']:
            criteria['totebag'] = None
            break
        print("Please enter 'like', 'dislike', or press Enter to skip.")
    
    return criteria


def find_matching_students(df, criteria):
    """
    Find students matching the specified criteria using Pandas operations.
    
    Args:
        df: DataFrame with student data
        criteria: Dictionary with item preferences
    
    Returns:
        List of matching student names in alphabetical order
    """
    # Start with all rows
    mask = pd.Series([True] * len(df))
    
    # Apply each criterion
    if criteria['hoody'] is not None:
        mask = mask & (df['hoody'] == criteria['hoody'])
    
    if criteria['tshirt'] is not None:
        mask = mask & (df['tshirt'] == criteria['tshirt'])
    
    if criteria['totebag'] is not None:
        mask = mask & (df['totebag'] == criteria['totebag'])
    
    # Filter DataFrame and get sorted names
    matching_df = df[mask]
    sorted_names = matching_df['name'].sort_values().tolist()
    
    return sorted_names


def display_results(criteria, matching_students):
    """
    Display the search results in the required format.
    
    Args:
        criteria: The search criteria used
        matching_students: List of matching student names
    """
    criteria_desc = build_criteria_description(criteria)
    
    print("\n" + "=" * 60)
    print("SEARCH RESULTS")
    print("=" * 60)
    
    if matching_students:
        names_str = ", ".join(matching_students)
        print(f"\nThe students who meet the criteria [{criteria_desc}] are: {names_str}")
    else:
        print(f"\nThe students who meet the criteria [{criteria_desc}] are: None found")


def main():
    """Main program function."""
    print("\n" + "=" * 60)
    print("STUDENT UNION MERCHANDISE SURVEY SYSTEM")
    print("Version 1c: Using Pandas DataFrame")
    print("=" * 60)
    
    # Collect student data
    df = collect_data()
    
    if df.empty:
        print("\nNo student data was collected. Exiting program.")
        return
    
    print(f"\nData collection complete. {len(df)} student(s) recorded.")
    
    # Allow multiple queries
    while True:
        criteria = get_criteria()
        
        # Check if any criteria was specified
        if all(v is None for v in criteria.values()):
            print("\nNo criteria specified. Showing all students:")
            matching = df['name'].sort_values().tolist()
            display_results(criteria, matching)
        else:
            matching = find_matching_students(df, criteria)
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
