
from bcd_logic import two_digit_bcd_adder


def exhaustive_test():

    total_tests = 0
    passed_tests = 0
    failed_tests = 0

    failed_cases = []

    # Test every possible pair of two-digit numbers
    for num1 in range(100):
        for num2 in range(100):

            result = two_digit_bcd_adder(num1, num2)

            actual = result["final_decimal"]
            expected = num1 + num2

            total_tests += 1

            if actual == expected:
                passed_tests += 1
            else:
                failed_tests += 1

                failed_cases.append({
                    "Input 1": num1,
                    "Input 2": num2,
                    "Expected": expected,
                    "Actual": actual
                })

    # Display test summary
    print("\nEXHAUSTIVE TESTING REPORT")
    print("=========================")

    print("Total Tests:", total_tests)
    print("Passed Tests:", passed_tests)
    print("Failed Tests:", failed_tests)

    if failed_tests == 0:
        print("\nRESULT: ALL TESTS PASSED")
    else:
        print("\nRESULT: SOME TESTS FAILED")

        print("\nFailed Test Cases:")

        for case in failed_cases:
            print(case)


if __name__ == "__main__":
    exhaustive_test()
