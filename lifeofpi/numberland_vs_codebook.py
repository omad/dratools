import math

# --- 1. SETUP: Define Clue and Puzzle Constants ---

CLUE_GROUPS = ["IVVV", "A", "IVV", "VK", "VK", "VVV", "VV", "IV", "VK", "VI", "VV", "VK", "IVVV", "VI"]
LISTED_COORDS = {"S_deg": 35, "S_min_major": 23, "E_deg": 149, "E_min_major": 6}
SUCCESS_THRESHOLD = 4  # How many digits must match the original decimals to be considered a "strong" match

# --- 2. DEFINE THEORIES FOR EACH PUZZLE PIECE ---

def get_numberland_mappings(groups):
    """
    Returns a dictionary of different ways to interpret the "Numberland" clue groups.
    Each mapping converts the list of 14 clue groups into a list of 14 numbers.
    """
    mappings = {}

    # Theory N1: Additive Values (our first attempt)
    # I=1, V=5, A=1 (Ace), K=0 (King/10)
    additive_map = {'I': 1, 'V': 5, 'A': 1, 'K': 0}
    additive_seq = [sum(additive_map.get(char, 0) for char in group) % 10 for group in groups]
    mappings["Additive (I=1, V=5)"] = additive_seq

    # Theory N2: Letter Count (a very common puzzle method)
    # The value is the number of letters in the group.
    count_seq = [len(group) for group in groups]
    mappings["Letter Count"] = count_seq
    
    return mappings

def get_codebook_keys(keywords, length):
    """
    Returns a dictionary of different numerical keys based on keywords.
    A=1, B=2, ..., Z=26. The key is repeated to the required length.
    """
    keys = {}
    for keyword in keywords:
        base_key = [(ord(char.upper()) - ord('A') + 1) for char in keyword]
        repeated_key = [base_key[i % len(base_key)] for i in range(length)]
        keys[keyword] = repeated_key
    return keys

# --- 3. DEFINE CALCULATION AND VALIDATION LOGIC ---

def calculate_sequence(n_seq, c_seq, method):
    """Applies the specified calculation method to the number sequences."""
    results = []
    for i in range(len(n_seq)):
        n, c = n_seq[i], c_seq[i]
        if method == "N - C":
            results.append((n - c + 10) % 10)
        elif method == "C - N":
            results.append((c - n + 10) % 10)
        elif method == "N + C":
            results.append((n + c) % 10)
    return "".join(map(str, results))

def check_solution(result_digits, original_coords):
    """Checks if a 6-digit result is a plausible coordinate set."""
    if len(result_digits) != 6:
        return None, 0

    s_min_decimal = int(result_digits[0:3])
    e_min_decimal = int(result_digits[3:6])
    
    # Create the full coordinate string for display
    s_deg = original_coords["S_deg"]
    s_min_major = original_coords["S_min_major"]
    e_deg = original_coords["E_deg"]
    e_min_major = original_coords["E_min_major"]
    
    # Geographic validity check (minutes must be < 60)
    s_min_full = float(f"{s_min_major}.{s_min_decimal}")
    e_min_full = float(f"{e_min_major}.{e_min_decimal}")
    if s_min_full >= 60 or e_min_full >= 60:
        return None, 0
    
    # Similarity check: Compare with original decimals 665 and 315
    original_decimals = "665315"
    matches = sum(1 for i in range(6) if result_digits[i] == original_decimals[i])
    
    formatted_coords = f"S {s_deg}° {s_min_major}.{s_min_decimal} E {e_deg}° {e_min_major}.{e_min_decimal}"
    return formatted_coords, matches

# --- 4. MAIN SOLVER ---

def run_solver():
    """Iterates through all theories and prints plausible results."""
    print("--- Geocache Solver Initialized ---")
    
    all_nl_mappings = get_numberland_mappings(CLUE_GROUPS)
    all_cb_keys = get_codebook_keys(["SIMONSINGH", "CODEBOOK", "NUMBERLAND"], len(CLUE_GROUPS))
    calculation_methods = ["N - C", "C - N", "N + C"]
    
    # This defines which parts of the 14-group clue we will test
    # to derive the 6 final digits.
    group_slices_to_test = {
        "First 6 Groups": slice(0, 6),
        "Last 6 Groups": slice(8, 14), # Skips groups 7 and 8
        "Middle 6 Groups": slice(4, 10)
    }
    
    found_solutions = []

    for nl_name, nl_seq in all_nl_mappings.items():
        for cb_name, cb_seq in all_cb_keys.items():
            for method in calculation_methods:
                for slice_name, group_slice in group_slices_to_test.items():
                    
                    # Apply the slice to get a 6-element sequence for testing
                    sliced_nl_seq = nl_seq[group_slice]
                    sliced_cb_seq = cb_seq[group_slice]

                    # Perform the calculation
                    final_digits = calculate_sequence(sliced_nl_seq, sliced_cb_seq, method)
                    
                    # Check if the result is a valid and similar coordinate
                    coords, matches = check_solution(final_digits, LISTED_COORDS)
                    
                    if coords and matches >= SUCCESS_THRESHOLD:
                        solution_details = {
                            "coords": coords,
                            "matches": matches,
                            "nl_map": nl_name,
                            "cb_key": cb_name,
                            "method": method,
                            "slice": slice_name
                        }
                        found_solutions.append(solution_details)

    print("\n--- Search Complete. Plausible Solutions Found: ---")
    if not found_solutions:
        print("No strong solutions found. The puzzle may use a different logic.")
    else:
        # Sort solutions by the number of matching digits (best first)
        found_solutions.sort(key=lambda x: x["matches"], reverse=True)
        for sol in found_solutions:
            print(f"\nCoordinates: {sol['coords']} ({sol['matches']}/6 matching digits)")
            print(f"  - NL Mapping: '{sol['nl_map']}'")
            print(f"  - CB Keyword: '{sol['cb_key']}'")
            print(f"  - Calculation: '{sol['method']}'")
            print(f"  - Clue Slice:  '{sol['slice']}'")

# --- Run the solver ---
run_solver()