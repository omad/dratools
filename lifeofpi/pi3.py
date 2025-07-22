# A script to solve the "Life of Pi" geocaching puzzle with dynamic Pi calculation.
# This version processes the codes in a clockwise order starting from the bottom-left.
import decimal

def calculate_pi_digits(num_digits):
    """
    Calculates digits of Pi using the Gauss-Legendre algorithm.
    This function is self-contained and uses Python's standard 'decimal' library.

    Args:
        num_digits (int): The number of digits of Pi to calculate after the decimal point.

    Returns:
        str: A string containing the specified number of digits.
    """
    # Set precision for the decimal module. Add a few extra digits for safety.
    decimal.getcontext().prec = num_digits + 5
    
    # Initialize Gauss-Legendre constants as high-precision Decimals
    a = decimal.Decimal(1)
    b = decimal.Decimal(1) / decimal.Decimal(2).sqrt()
    t = decimal.Decimal(1) / decimal.Decimal(4)
    p = decimal.Decimal(1)

    # Iterate to converge on Pi. 4-5 iterations are sufficient for hundreds of digits.
    for _ in range(5): 
        a_next = (a + b) / 2
        b_next = (a * b).sqrt()
        t_next = t - p * (a - a_next)**2
        p_next = 2 * p
        
        # Update values for the next iteration
        a, b, t, p = a_next, b_next, t_next, p_next
    
    # The final calculation for Pi
    pi_value = (a + b)**2 / (4 * t)
    
    # Convert the Decimal object to a string and return the digits after '3.'
    pi_string = str(pi_value)
    return pi_string[2:num_digits+2]


def solve_life_of_pi_puzzle():
    """
    Decodes the letter strings from the puzzle to find the final coordinate digits.
    """
    # 1. Calculate the required digits of Pi dynamically.
    # The largest index is 173, so we need at least 174 digits. We'll calculate 200.
    print("Calculating digits of Pi...")
    pi_digits_after_decimal = calculate_pi_digits(200)
    print("...calculation complete.\n")

    # 2. John Napier's "location arithmetic" binary system mapping.
    napier_map = {
        'a': 1,   # 2^0
        'b': 2,   # 2^1
        'c': 4,   # 2^2
        'd': 8,   # 2^3
        'e': 16,  # 2^4
        'f': 32,  # 2^5
        'g': 64,  # 2^6
        'h': 128  # 2^7
    }

    # 3. The sequence of letter strings, ordered clockwise starting from the bottom-left.
    letter_strings = [
        'abdeg', # Start: Bottom-Left
        'abcde', # Up the left side
        'acdeg',
        'abefg',
        'abdef',
        'abdfg', # Top-Left
        'adefg', # Across the top
        'bcdeg',
        'abceg',
        'abcef', # Top-Right
        'abcfh', # Down the right side
        'abcdf',
        'acefg',
        'bcefg',
        'acdfh', # Bottom-Right
    ]

    final_digits = []
    print("--- Decoding Process (Clockwise Order) ---")
    print(f"{'String':<8} | {'Napier Value (Index)':<22} | {'Digit from Pi'}")
    print("-" * 55)

    for s in letter_strings:
        # Calculate the Napier value by summing the values of the letters.
        napier_value = sum(napier_map[char] for char in s)
        
        # Use the value as a 1-based index. Python strings are 0-indexed, so subtract 1.
        pi_index = napier_value - 1
        
        # Get the digit from our calculated pi_digits string.
        digit = pi_digits_after_decimal[pi_index]
        
        # Add the resulting digit to our list.
        final_digits.append(digit)
        
        # Print a step-by-step breakdown of the conversion.
        print(f"{s:<8} | {napier_value:<22} | {digit}")

    # Print the final combined sequence of digits.
    print("\n--- Final Result ---")
    final_sequence = "".join(final_digits)
    print(f"The complete sequence of 15 digits is: {final_sequence}")


# Run the solver function
if __name__ == "__main__":
    solve_life_of_pi_puzzle()