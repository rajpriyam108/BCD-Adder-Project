
import streamlit as st
import matplotlib.pyplot as plt

from bcd_logic import (
    single_digit_bcd_adder,
    two_digit_bcd_adder
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="BCD Adder Simulator",
    page_icon="🔢",
    layout="wide"
)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🔢 BCD Adder Simulator")

st.write(
    "An interactive simulator demonstrating "
    "single-digit and cascaded two-digit BCD addition."
)

st.info(
    "BCD (Binary Coded Decimal) represents each "
    "decimal digit using a 4-bit binary code. "
    "If the binary sum exceeds 9, add 0110 for correction."
)

st.divider()


# --------------------------------------------------
# HELPER FUNCTION: DISPLAY ONE ADDITION STAGE
# --------------------------------------------------

def display_stage(result, title):

    st.subheader(title)

    st.write(
        f"**Binary Addition:** "
        f"{result['input_a']} + {result['input_b']} "
        f"+ {result['carry_in']}"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.caption("Input A (BCD)")
        st.code(format(result["input_a"], "04b"))

    with col2:
        st.caption("Input B (BCD)")
        st.code(format(result["input_b"], "04b"))

    st.caption("Carry-In")
    st.code(str(result["carry_in"]))

    st.markdown("#### 1. Initial Binary Addition")

    st.code(result["binary_sum"])

    if result["binary_carry"]:
        st.caption(
            f"Initial binary carry: {result['binary_carry']}"
        )

    st.markdown("#### 2. BCD Correction")

    if result["correction_required"]:
        st.warning(
            "Correction required: Yes. Add 0110 (decimal 6)."
        )
    else:
        st.success("Correction required: No.")

    st.caption("Correction value")
    st.code(result["correction_value"])

    st.markdown("#### 3. Corrected Result")

    st.caption("Complete 5-bit result: Carry-Out + BCD Digit")
    st.code(result["corrected_result"])

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "BCD Output Digit",
            result["result_bcd"]
        )

    with col2:
        st.metric(
            "Carry-Out",
            result["carry_out"]
        )

    st.caption(
        f"Decimal result of this digit stage: "
        f"{result['decimal_result']}"
    )


# --------------------------------------------------
# PERFORMANCE ANALYSIS CALCULATIONS
# --------------------------------------------------

@st.cache_data
def calculate_performance():

    total_tests = 0

    correction_by_stage = {
        "Units": 0,
        "Tens": 0
    }

    carry_by_stage = {
        "Units": 0,
        "Tens": 0
    }

    # Test all 10,000 input combinations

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

            # Count Carry-Outs

            if units["carry_out"] == 1:
                carry_by_stage["Units"] += 1

            if tens["carry_out"] == 1:
                carry_by_stage["Tens"] += 1

    # Calculate totals

    correction_count = sum(correction_by_stage.values())
    carry_count = sum(carry_by_stage.values())

    total_stage_operations = total_tests * 2

    correction_percentage = (
        correction_count / total_stage_operations
    ) * 100

    carry_percentage = (
        carry_count / total_stage_operations
    ) * 100

    return {
        "total_tests": total_tests,
        "correction_by_stage": correction_by_stage,
        "carry_by_stage": carry_by_stage,
        "correction_count": correction_count,
        "carry_count": carry_count,
        "correction_percentage": correction_percentage,
        "carry_percentage": carry_percentage
    }


# --------------------------------------------------
# PERFORMANCE ANALYSIS PAGE
# --------------------------------------------------

def performance_analysis_page():

    st.header("📊 BCD Adder Performance Analysis")

    st.write(
        "This section evaluates the BCD adder using "
        "all possible two-digit input combinations."
    )

    with st.spinner("Analyzing all 10,000 input combinations..."):
        data = calculate_performance()

    st.success("Performance analysis completed successfully.")

    # ----------------------------------------------
    # 1. NUMERICAL PERFORMANCE RESULTS
    # ----------------------------------------------

    st.subheader("1. Numerical Performance Results")

    st.metric(
        "Total Input Combinations",
        f"{data['total_tests']:,}"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total BCD Corrections",
            f"{data['correction_count']:,}"
        )

        st.metric(
            "Correction Percentage",
            f"{data['correction_percentage']:.2f}%"
        )

    with col2:

        st.metric(
            "Total Carry-Outs",
            f"{data['carry_count']:,}"
        )

        st.metric(
            "Carry Percentage",
            f"{data['carry_percentage']:.2f}%"
        )

    st.caption(
        "Percentages are calculated over 20,000 digit-stage "
        "operations (10,000 combinations × 2 stages)."
    )

    st.divider()

    # ----------------------------------------------
    # 2. COMBINED CORRECTION AND CARRY GRAPH
    # ----------------------------------------------

    st.subheader("2. BCD Correction and Carry-Out Analysis")

    stages = ["Units", "Tens"]

    correction_values = [
        data["correction_by_stage"]["Units"],
        data["correction_by_stage"]["Tens"]
    ]

    carry_values = [
        data["carry_by_stage"]["Units"],
        data["carry_by_stage"]["Tens"]
    ]

    positions = [0, 1]
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.bar(
        [p - width / 2 for p in positions],
        correction_values,
        width,
        label="BCD Corrections"
    )

    ax.bar(
        [p + width / 2 for p in positions],
        carry_values,
        width,
        label="Carry-Outs"
    )

    ax.set_title("BCD Correction and Carry-Out Analysis")
    ax.set_xlabel("Adder Stage")
    ax.set_ylabel("Number of Occurrences")

    ax.set_xticks(positions)
    ax.set_xticklabels(stages)

    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # ----------------------------------------------
    # 3. STAGE-WISE PERFORMANCE TABLE
    # ----------------------------------------------

    st.subheader("3. Stage-Wise Performance")

    performance_table = []

    for stage in stages:

        corrections = data["correction_by_stage"][stage]
        carries = data["carry_by_stage"][stage]

        performance_table.append({
            "Adder Stage": stage,
            "BCD Corrections": corrections,
            "Carry-Outs": carries,
            "Correction Rate": (
                f"{corrections / data['total_tests'] * 100:.2f}%"
            ),
            "Carry Rate": (
                f"{carries / data['total_tests'] * 100:.2f}%"
            )
        })

    st.table(performance_table)

    # ----------------------------------------------
    # 4. TECHNICAL OBSERVATION
    # ----------------------------------------------

    st.subheader("4. Technical Observation")

    st.write(
        "The correction and carry-out counts are equal "
        "because a valid BCD digit addition that requires "
        "correction also generates a decimal carry."
    )

    st.write(
        "The Tens stage has more correction and carry-out "
        "occurrences because it receives the Carry-In "
        "generated by the Units stage."
    )

    st.info(
        "The graph demonstrates the correction and carry "
        "generation behaviour of the two cascaded BCD adder stages."
    )

    st.divider()

    # ----------------------------------------------
    # 5. PERFORMANCE ANALYSIS CONCLUSION
    # ----------------------------------------------

    st.subheader("5. Performance Analysis Conclusion")

    st.write(
        f"The BCD adder was evaluated using "
        f"{data['total_tests']:,} input combinations. "
        f"A total of {data['correction_count']:,} BCD corrections "
        f"and {data['carry_count']:,} carry-outs were observed "
        f"across both adder stages."
    )

    st.success(
        "The performance analysis demonstrates the BCD "
        "correction and carry propagation behaviour."
    )


# --------------------------------------------------
# MAIN NAVIGATION
# --------------------------------------------------

section = st.radio(
    "Select Application Section",
    [
        "BCD Addition Simulator",
        "Performance Analysis"
    ],
    horizontal=True
)

st.divider()


# --------------------------------------------------
# BCD ADDITION SIMULATOR
# --------------------------------------------------

if section == "BCD Addition Simulator":

    mode = st.radio(
        "Select BCD Adder Mode",
        [
            "Single-Digit Addition",
            "Two-Digit Addition"
        ],
        horizontal=True
    )

    st.divider()

    # ----------------------------------------------
    # SINGLE-DIGIT BCD ADDITION
    # ----------------------------------------------

    if mode == "Single-Digit Addition":

        st.header("Single-Digit BCD Adder")

        st.write(
            "Add two decimal digits (0–9) with a Carry-In of 0 or 1."
        )

        col1, col2 = st.columns(2)

        with col1:
            a = st.number_input(
                "First BCD Digit (A)",
                min_value=0,
                max_value=9,
                value=5,
                step=1
            )

        with col2:
            b = st.number_input(
                "Second BCD Digit (B)",
                min_value=0,
                max_value=9,
                value=8,
                step=1
            )

        cin = st.selectbox(
            "Carry-In",
            [0, 1]
        )

        if st.button(
            "Perform BCD Addition",
            type="primary",
            use_container_width=True
        ):

            try:

                result = single_digit_bcd_adder(
                    int(a), int(b), cin
                )

                st.divider()

                display_stage(
                    result,
                    "Addition Process"
                )

                st.divider()

                st.subheader("Final Output")

                st.success(
                    f"{a} + {b} + {cin} = "
                    f"{result['decimal_result']}"
                )

                st.write("**Final BCD Digit:**")

                st.code(result["result_bcd"])

                st.write(
                    "**Final Carry-Out:** "
                    f"{result['carry_out']}"
                )

            except ValueError as error:

                st.error(str(error))

    # ----------------------------------------------
    # TWO-DIGIT CASCADED BCD ADDITION
    # ----------------------------------------------

    else:

        st.header("Two-Digit Cascaded BCD Adder")

        st.write(
            "Add two decimal numbers between 00 and 99 "
            "using two cascaded single-digit BCD adders."
        )

        col1, col2 = st.columns(2)

        with col1:
            num1 = st.number_input(
                "First Number",
                min_value=0,
                max_value=99,
                value=25,
                step=1
            )

        with col2:
            num2 = st.number_input(
                "Second Number",
                min_value=0,
                max_value=99,
                value=38,
                step=1
            )

        if st.button(
            "Perform Two-Digit Addition",
            type="primary",
            use_container_width=True
        ):

            try:

                result = two_digit_bcd_adder(
                    int(num1), int(num2)
                )

                units = result["units_stage"]
                tens = result["tens_stage"]

                st.divider()

                # UNITS STAGE

                display_stage(
                    units,
                    "Step 1: Units Digit Addition"
                )

                st.info(
                    f"Units Carry-Out = {units['carry_out']}. "
                    "This value becomes the Carry-In "
                    "for the Tens Digit Adder."
                )

                st.divider()

                # TENS STAGE

                display_stage(
                    tens,
                    "Step 2: Tens Digit Addition"
                )

                st.info(
                    f"Tens Carry-Out = {tens['carry_out']}. "
                    "This becomes the Hundreds Digit."
                )

                st.divider()

                # FINAL OUTPUT

                st.header("Final Output")

                st.success(
                    f"{num1:02d} + {num2:02d} = "
                    f"{result['final_decimal']}"
                )

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Hundreds",
                        result["hundreds_digit"]
                    )

                with col2:
                    st.metric(
                        "Tens BCD",
                        result["final_tens"]
                    )

                with col3:
                    st.metric(
                        "Units BCD",
                        result["final_units"]
                    )

                st.markdown("#### Final BCD Representation")

                st.code(
                    f"{result['final_bcd'][0:4]} "
                    f"{result['final_bcd'][4:8]} "
                    f"{result['final_bcd'][8:12]}"
                )

                st.caption(
                    "The final BCD output contains three 4-bit groups: "
                    "Hundreds, Tens and Units."
                )

            except ValueError as error:

                st.error(str(error))


# --------------------------------------------------
# PERFORMANCE ANALYSIS SECTION
# --------------------------------------------------

else:

    performance_analysis_page()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "BCD Adder Simulator | Computational Thinking Project"
)
