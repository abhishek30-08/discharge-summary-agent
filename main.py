from tools.pdf_reader import extract_text

from agent.extractor import (
    extract_diagnosis,
    extract_pending_results,
    extract_discharge_condition,
    extract_medications
)

from agent.state import AgentState

from agent.tracer import add_trace

from agent.validator import check_missing_fields

from agent.conflict_detector import detect_conflicts

from agent.summary_generator import generate_summary

from agent.file_writer import (
    save_summary,
    save_trace,
    save_final_output
)


def main():

    print("Reading PDF...")

    # Read PDF
    text = extract_text("sample_data/patient.pdf")

    # Create State
    state = AgentState()

    print("Extracting Diagnosis...")

    state.diagnosis = extract_diagnosis(text)

    add_trace(
        state,
        "Diagnosis Extraction",
        state.diagnosis
    )

    print("Extracting Pending Results...")

    state.pending_results = extract_pending_results(text)

    add_trace(
        state,
        "Pending Results Extraction",
        state.pending_results
    )

    print("Extracting Discharge Condition...")

    state.discharge_condition = extract_discharge_condition(text)

    add_trace(
        state,
        "Discharge Condition Extraction",
        state.discharge_condition
    )

    print("Extracting Medications...")

    state.medications = extract_medications(text)

    add_trace(
        state,
        "Medication Extraction",
        state.medications
    )

    print("Checking Missing Fields...")

    missing = check_missing_fields(state)

    add_trace(
        state,
        "Missing Field Check",
        missing
    )

    print("Checking Conflicts...")

    conflicts = detect_conflicts(state)

    add_trace(
        state,
        "Conflict Detection",
        conflicts
    )

    print("Generating Summary...")

    summary = generate_summary(state)

    # Save outputs
    save_summary(summary)

    save_trace(state.trace)

    save_final_output(state)

    print("\n========== DISCHARGE SUMMARY ==========\n")

    print(summary)

    print("\n========== TRACE LOG ==========\n")

    for item in state.trace:
        print(item)

    print("\nFiles saved successfully:")
    print("outputs/summary.txt")
    print("outputs/trace.json")
    print("outputs/final_output.json")


if __name__ == "__main__":
    main()