def run_final_conversion():
    """
    Takes the decrypted letter strings and applies final conversion
    methods (A1Z26 and Phone Keypad) to find the coordinate digits.
    """
    # The results from our previous run
    decrypted_texts = {
        "SIMONSINGH": "YTZRSXCTZZSXES",
        "CODEBOOK": "ONIBEBWWDSHBPS",
        "NUMBERLAND": "DHZEBYZGSDXLEF",
        "WANNASSA": "UBYSFXSGJGXSQO",
        "VS": "VJQNKXPOKOPNVO"
    }

    original_coords = {"S_deg": 35, "S_min_major": 23, "E_deg": 149, "E_min_major": 6}
    original_decimals = "665315"
    SUCCESS_THRESHOLD = 4 # How many digits should match to be a "strong" candidate

    print("--- Final Conversion Layer Activated ---")

    # --- Conversion Method 1: A1Z26 (mod 10) ---
    print("\n## Testing Method 1: A1Z26 Cipher (A=0, B=1...) ##")
    for keyword, text in decrypted_texts.items():
        # Convert A=0, B=1... Z=25, then take the last digit
        digits = "".join([str((ord(char) - ord('A')) % 10) for char in text])
        # We only need the first 6 digits for the decimals
        check_digits = digits[0:6]
        
        s_min_full = float(f"{original_coords['S_min_major']}.{check_digits[0:3]}")
        e_min_full = float(f"{original_coords['E_min_major']}.{check_digits[3:6]}")
        
        # Check for geographic validity
        if s_min_full < 60 and e_min_full < 60:
            matches = sum(1 for i in range(6) if check_digits[i] == original_decimals[i])
            if matches >= SUCCESS_THRESHOLD:
                coords = f"S {original_coords['S_deg']}° {s_min_full:.3f} E {original_coords['E_deg']}° {e_min_full:.3f}"
                print(f"\nSTRONG MATCH FOUND with keyword '{keyword}':")
                print(f"  - Decrypted Text: {text}")
                print(f"  - Converted Digits: {check_digits}")
                print(f"  - Final Coordinates: {coords} ({matches}/6 matches)")


    # --- Conversion Method 2: Phone Keypad ---
    print("\n## Testing Method 2: Phone Keypad Cipher ##")
    keypad_map = {
        'A': '2', 'B': '2', 'C': '2', 'D': '3', 'E': '3', 'F': '3',
        'G': '4', 'H': '4', 'I': '4', 'J': '5', 'K': '5', 'L': '5',
        'M': '6', 'N': '6', 'O': '6', 'P': '7', 'Q': '7', 'R': '7', 'S': '7',
        'T': '8', 'U': '8', 'V': '8', 'W': '9', 'X': '9', 'Y': '9', 'Z': '9'
    }
    for keyword, text in decrypted_texts.items():
        digits = "".join([keypad_map.get(char, '0') for char in text])
        check_digits = digits[0:6]

        s_min_full = float(f"{original_coords['S_min_major']}.{check_digits[0:3]}")
        e_min_full = float(f"{original_coords['E_min_major']}.{check_digits[3:6]}")

        if s_min_full < 60 and e_min_full < 60:
            matches = sum(1 for i in range(6) if check_digits[i] == original_decimals[i])
            if matches >= SUCCESS_THRESHOLD:
                coords = f"S {original_coords['S_deg']}° {s_min_full:.3f} E {original_coords['E_deg']}° {e_min_full:.3f}"
                print(f"\nSTRONG MATCH FOUND with keyword '{keyword}':")
                print(f"  - Decrypted Text: {text}")
                print(f"  - Converted Digits: {check_digits}")
                print(f"  - Final Coordinates: {coords} ({matches}/6 matches)")

    print("\n------------------------------------")
    print("If a strong match was found, that is almost certainly your answer!")

# Run the final conversion check
run_final_conversion()