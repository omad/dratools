def solve_vigenere_theory():
    """
    Solves the geocache puzzle using the Vigenère cipher theory.
    1. Converts clue to numbers via letter count.
    2. Converts numbers to ciphertext letters (0=A, 1=B...).
    3. Decrypts using the keyword SIMONSINGH.
    4. Prints the final decrypted plaintext to find the coordinates.
    """
    clue_groups = ["IVVV", "A", "IVV", "VK", "VK", "VVV", "VV", "IV", "VK", "VI", "VV", "VK", "IVVV", "VI"]
    keyword = "SIMONSINGH"
    
    print("--- Vigenère Cipher Solver ---")

    # Step 1: Generate number sequence using Letter Count
    number_sequence = [len(group) for group in clue_groups]
    print(f"\n1. Numberland Sequence (from Letter Count):")
    print(f"   {number_sequence}")

    # Step 2: Convert numbers to ciphertext (A=0, B=1, ...)
    # We use chr(num + 65) which maps 0->'A', 1->'B', etc.
    ciphertext = "".join([chr(n + 65) for n in number_sequence])
    print(f"\n2. Ciphertext (0=A, 1=B, etc.):")
    print(f"   {ciphertext}")

    # Step 3: Decrypt using the Vigenère cipher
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

    print(f"\n3. Decrypted Plaintext using keyword '{keyword}':")
    print(f"   >>> {decrypted_text} <<<")
    
    print("\n4. Analysis:")
    print("   Look for the 6 decimal digits for the coordinates within the result above.")
    print("   The format should be S 35 23.XXX E 149 06.YYY.")
    print("   The original decimals were .665 and .315 for comparison.")

# Run the new solver
solve_vigenere_theory()