
import matplotlib.pyplot as plt
from bcd_logic import two_digit_bcd_adder

# -----------------------------------------
# STEP 1: Initialize counters
# -----------------------------------------

total_tests = 0
correction_count = 0
carry_count = 0

correction_by_stage = {
    "Units": 0,
    "Tens": 0
}

carry_by_stage = {
    "Units": 0,
    "Tens": 0
}

# -----------------------------------------
# STEP 2: Analyze all input combinations
# -----------------------------------------

for num1 in range(100):
    for num2 in range(100):

        result = two_digit_bcd_adder(num1, num2)

        units = result["units_stage"]
        tens = result["tens_stage"]

        total_tests += 1

        # Count BCD corrections
        if units["correction_required"]:
            correction_by_stage["Units"] += 1

        if tens["correction_required"]:
            correction_by_stage["Tens"] += 1

        # Count carry-outs
        if units["carry_out"] == 1:
            carry_by_stage["Units"] += 1

        if tens["carry_out"] == 1:
            carry_by_stage["Tens"] += 1

# -----------------------------------------
# STEP 3: Calculate total statistics
# -----------------------------------------

correction_count = (
    correction_by_stage["Units"]
    + correction_by_stage["Tens"]
)

carry_count = (
    carry_by_stage["Units"]
    + carry_by_stage["Tens"]
)

correction_percentage = (
    correction_count / (total_tests * 2)
) * 100

carry_percentage = (
    carry_count / (total_tests * 2)
) * 100

# -----------------------------------------
# STEP 4: Display numerical results
# -----------------------------------------

print("\nBCD ADDER PERFORMANCE ANALYSIS")
print("================================")

print("Total Input Combinations:", total_tests)

print("\nBCD Correction Analysis")
print("-----------------------")
print("Units Corrections:", correction_by_stage["Units"])
print("Tens Corrections:", correction_by_stage["Tens"])
print("Total Corrections:", correction_count)
print(f"Correction Percentage: {correction_percentage:.2f}%")

print("\nCarry Analysis")
print("--------------")
print("Units Carry-Outs:", carry_by_stage["Units"])
print("Tens Carry-Outs:", carry_by_stage["Tens"])
print("Total Carry-Outs:", carry_count)
print(f"Carry Percentage: {carry_percentage:.2f}%")

# -----------------------------------------
# STEP 5: Graph 1 - BCD Correction Analysis
# -----------------------------------------

stages = ["Units", "Tens"]

correction_values = [
    correction_by_stage["Units"],
    correction_by_stage["Tens"]
]

plt.figure(figsize=(8, 5))

plt.bar(stages, correction_values)

plt.title("BCD Correction Analysis")
plt.xlabel("Adder Stage")
plt.ylabel("Number of Corrections")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("correction_analysis.png")
plt.show()

# -----------------------------------------
# STEP 6: Graph 2 - Carry Analysis
# -----------------------------------------

carry_values = [
    carry_by_stage["Units"],
    carry_by_stage["Tens"]
]

plt.figure(figsize=(8, 5))

plt.bar(stages, carry_values)

plt.title("Carry-Out Analysis")
plt.xlabel("Adder Stage")
plt.ylabel("Number of Carry-Outs")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig("carry_analysis.png")
plt.show()

# -----------------------------------------
# STEP 7: Parameter Variation Analysis
# -----------------------------------------

fixed_input = 38

input_values = list(range(0, 100, 10))
output_values = []

print("\nPARAMETER VARIATION ANALYSIS")
print("============================")

print("Fixed Second Input:", fixed_input)
print("\nFirst Input | Second Input | Final Output")

for first_input in input_values:

    result = two_digit_bcd_adder(
        first_input,
        fixed_input
    )

    output = result["final_decimal"]
    output_values.append(output)

    print(
        f"{first_input:02d}          | "
        f"{fixed_input:02d}           | {output:03d}"
    )

# -----------------------------------------
# STEP 8: Generate Parameter Variation Graph
# -----------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(
    input_values,
    output_values,
    marker="o"
)

plt.title("Effect of First Input on Final Sum")
plt.xlabel("First Input Number")
plt.ylabel("Final Decimal Output")

plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig("parameter_variation.png")
plt.show()
