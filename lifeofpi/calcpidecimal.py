from decimal import Decimal, getcontext

def _atan_decimal(x, target_precision):
    """
    Calculates arctan(x) using its Taylor series.
    Converges well for |x| <= 1.
    """
    # Set a higher precision for internal calculations to avoid premature rounding
    original_prec = getcontext().prec
    getcontext().prec = target_precision + 5 # Add a buffer for intermediate steps

    sum_val = Decimal(0)
    power_x = x
    denominator = Decimal(1)
    sign = 1

    # Threshold for when terms become insignificant
    # We check against the original desired precision, not the buffered one.
    term_magnitude_threshold = Decimal(1) / (Decimal(10) ** target_precision)

    k = 0
    while True:
        current_term = sign * (power_x / denominator)
        sum_val += current_term

        # Check for convergence: if the term is tiny, we're done.
        # The 'and k > 0' ensures at least one term is added.
        if current_term.copy_abs() < term_magnitude_threshold and k > 0:
            break

        # For the next term
        power_x *= x * x # x^3, x^5, x^7, ...
        denominator += 2
        sign *= -1
        k += 1

        # Failsafe to prevent extremely long loops for very high precision or bad series
        if k > target_precision * 2:
             # This means the series isn't converging fast enough for the set precision
             # or the precision needs to be much higher than the actual number of iterations.
            break

    getcontext().prec = original_prec # Reset precision
    return sum_val

def calculate_pi_decimal_machin(digits):
    """
    Calculates Pi to the specified number of digits using the decimal module
    and Machin's-like formula.
    """
    if not isinstance(digits, int) or digits < 1:
        raise ValueError("Digits must be a positive integer.")

    # Set the global precision for Decimal operations.
    # prec refers to the total number of significant digits.
    # We need digits + 1 for the '3' before the decimal.
    getcontext().prec = digits + 1

    one = Decimal(1)
    four = Decimal(4)
    five = Decimal(5)
    two_three_nine = Decimal(239)

    # Calculate arctan(1/5) and arctan(1/239) using our custom function
    # Pass the total precision needed for the arctan calculations
    atan_1_5 = _atan_decimal(one / five, digits + 1)
    atan_1_239 = _atan_decimal(one / two_three_nine, digits + 1)

    # Apply Machin's formula: pi/4 = 4 * atan(1/5) - atan(1/239)
    pi_val = four * (four * atan_1_5 - atan_1_239)

    # Return as a string, formatted to the requested number of digits after the decimal point
    return str(pi_val)[:digits + 2] # +2 for "3."


# --- Example Usage ---
if __name__ == "__main__":
    print("\n--- Using decimal module (Machin's Formula) ---")

    # Example 1: 50 digits
    num_digits_1 = 50
    pi_50 = calculate_pi_decimal_machin(num_digits_1)
    print(f"Pi to {num_digits_1} digits: {pi_50}")

    print("\n--- Longer Example ---")
    # Example 2: 200 digits (adjust as needed, 500-1000 is feasible but slower than mpmath)
    num_digits_2 = 200
    pi_200 = calculate_pi_decimal_machin(num_digits_2)
    print(f"Pi to {num_digits_2} digits:\n{pi_200}")

    # For very large number of digits (e.g., 1000+), this method will be significantly slower
    # than mpmath, as mpmath uses more advanced algorithms.
    # num_digits_3 = 500
    # pi_500 = calculate_pi_decimal_machin(num_digits_3)
    # print(f"\nPi to {num_digits_3} digits:\n{pi_500}")