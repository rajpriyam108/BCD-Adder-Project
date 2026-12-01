
def single_digit_bcd_adder(a, b, cin=0):
    """
    Adds two BCD digits and a carry-in.
    Returns the corrected BCD digit and carry-out.
    """

    # Step 1: Validate inputs
    if not (isinstance(a, int) and isinstance(b, int)):
        raise ValueError("BCD inputs must be integers.")

    if not (0 <= a <= 9 and 0 <= b <= 9):
        raise ValueError("BCD digits must be between 0 and 9.")

    if cin not in (0, 1):
        raise ValueError("Carry-In must be 0 or 1.")

    # Step 2: Binary addition
    total = a + b + cin

    # Extract the lower 4 bits and the initial carry
    binary_sum = total & 0b1111
    carry4 = (total >> 4) & 1

    # Step 3: Extract binary sum bits
    d3 = (binary_sum >> 3) & 1
    d2 = (binary_sum >> 2) & 1
    d1 = (binary_sum >> 1) & 1

    # Step 4: BCD correction condition
    correction = (
        carry4 == 1
        or (d3 == 1 and d2 == 1)
        or (d3 == 1 and d1 == 1)
    )

    # Step 5: Add 0110 when correction is required
    correction_value = 0b0110 if correction else 0
    corrected_value = binary_sum + correction_value

    # Step 6: Extract final BCD digit and carry
    result_digit = corrected_value & 0b1111
    correction_carry = (corrected_value >> 4) & 1

    # Preserve the initial binary carry
    cout = carry4 | correction_carry

    # Complete 5-bit display: Carry-Out + BCD digit
    corrected_result_display = (
        format(cout, "01b") + format(result_digit, "04b")
    )

    return {
        "input_a": a,
        "input_b": b,
        "carry_in": cin,
        "binary_sum": format(binary_sum, "04b"),
        "binary_carry": carry4,
        "correction_required": correction,
        "correction_value": format(correction_value, "04b"),
        "corrected_result": corrected_result_display,
        "result_bcd": format(result_digit, "04b"),
        "carry_out": cout,
        "decimal_result": result_digit + (10 * cout)
    }


def two_digit_bcd_adder(num1, num2):
    """
    Adds two two-digit decimal numbers using
    cascaded single-digit BCD adders.
    """

    # Step 1: Validate inputs
    if not (isinstance(num1, int) and isinstance(num2, int)):
        raise ValueError("Inputs must be integers.")

    if not (0 <= num1 <= 99 and 0 <= num2 <= 99):
        raise ValueError("Inputs must be between 00 and 99.")

    # Step 2: Separate units and tens digits
    a_units = num1 % 10
    a_tens = num1 // 10

    b_units = num2 % 10
    b_tens = num2 // 10

    # Step 3: Add units digits
    units_result = single_digit_bcd_adder(
        a_units, b_units, 0
    )

    # Step 4: Transfer units carry to tens
    units_carry = units_result["carry_out"]

    tens_result = single_digit_bcd_adder(
        a_tens, b_tens, units_carry
    )

    # Step 5: Extract final digits
    final_units = units_result["result_bcd"]
    final_tens = tens_result["result_bcd"]
    hundreds = tens_result["carry_out"]

    # Step 6: Calculate final decimal result
    final_decimal = (
        hundreds * 100
        + int(final_tens, 2) * 10
        + int(final_units, 2)
    )

    # Step 7: Return complete result
    final_bcd = (
        format(hundreds, "04b")
        + final_tens
        + final_units
    )

    return {
        "input_1": num1,
        "input_2": num2,
        "units_stage": units_result,
        "tens_stage": tens_result,
        "hundreds_digit": hundreds,
        "final_units": final_units,
        "final_tens": final_tens,
        "final_decimal": final_decimal,
        "final_bcd": final_bcd
    }


# Run tests only when this file is executed directly
if __name__ == "__main__":

    print("SINGLE-DIGIT BCD ADDER")
    print("----------------------")

    result = single_digit_bcd_adder(5, 8, 0)

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nTWO-DIGIT BCD ADDER")
    print("-------------------")

    answer = two_digit_bcd_adder(25, 38)

    print("Input 1:", answer["input_1"])
    print("Input 2:", answer["input_2"])
    print("Final decimal result:", answer["final_decimal"])
    print("Final BCD:", answer["final_bcd"])

    print("\nMULTIPLE TWO-DIGIT TESTS")
    print("------------------------")

    test_cases = [
        (25, 38, 63),
        (47, 36, 83),
        (56, 78, 134),
        (99, 99, 198),
        (0, 0, 0),
        (10, 20, 30),
        (89, 11, 100)
    ]

    for a, b, expected in test_cases:
        result = two_digit_bcd_adder(a, b)
        actual = result["final_decimal"]

        status = "PASS" if actual == expected else "FAIL"

        print(
            f"{a:02d} + {b:02d} = {actual:03d} "
            f"| Expected: {expected:03d} | {status}"
        )
