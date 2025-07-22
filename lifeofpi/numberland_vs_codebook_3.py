def solve_systematically():
    """
    Tests the most promising theory by combining the additive value
    method with a Vigenère cipher against multiple keywords.
    """
    clue_groups = ["IVVV", "A", "IVV", "VK", "VK", "VVV", "VV", "IV", "VK", "VI", "VV", "VK", "IVVV", "VI"]
    
    # --- A list of the most probable keywords to test ---
    keywords_to_test = [
        "SIMONSINGH",      # The author of "The Code Book"
        "CODEBOOK",        # From the puzzle title
        "NUMBERLAND",      # From the puzzle title
        "WANNASSA",        # The suburb of the listed coordinates
        "VS"               # The word "versus" from the title
    ]

    print("--- Systematic Codebreaker Activated ---")
    print("Theory: 'Additive Values' + 'Vigenère Cipher'")

    # --- Step 1: Generate the number sequence from "Numberland" ---
    value_map = {'I': 1, 'V': 5, 'A': 1, 'K': 0}
    number_sequence = [sum(value_map.get(char, 0) for char in group) for group in clue_groups]
    
    print(f"\n1. Number Sequence (from Additive Values):")
    print(f"   {number_sequence}")

    # --- Step 2: Convert the number sequence to ciphertext ---
    # We use chr(num + 65) which maps 0->'A', 1->'B', etc.
    ciphertext = "".join([chr(n + 65) for n in number_sequence])
    
    print(f"\n2. Generated Ciphertext (0=A, 1=B, etc.):")
    print(f"   {ciphertext}")

    print("\n--- Step 3: Testing Keywords ---")
    
    # --- Step 3 & 4: Loop through keywords, decrypt, and print results ---
    for keyword in keywords_to_test:
        decrypted_text = ""
        key_len = len(keyword)
        
        for i, char_ct in enumerate(ciphertext):
            key_char = keyword[i % key_len]
            
            # Convert ciphertext and key characters to numbers (0-25)
            ct_val = ord(char_ct) - ord('A')
            key_val = ord(key_char) - ord('A')
            
            # Decrypt: (Ciphertext - Key) mod 26
            pt_val = (ct_val - key_val + 26) % 26
            
            # Convert back to a character
            decrypted_text += chr(pt_val + ord('A'))
            
        print(f"\nKeyword: {keyword}")
        print(f"Decrypted Text: >>> {decrypted_text} <<<")

    print("\n------------------------------------")
    print("Analysis: Examine the decrypted text for each keyword.")
    print("One of them should contain the six decimal digits needed for the cache.")
    print("Format: S 35 23.XXX E 149 06.YYY")

# Run the systematic solver
solve_systematically()