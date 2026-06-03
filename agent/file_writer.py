import json


def save_summary(summary):

    with open(
        "outputs/summary.txt",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(summary)


def save_trace(trace):

    with open(
        "outputs/trace.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            trace,
            f,
            indent=4
        )


def save_final_output(state):

    final_output = {
        "diagnosis": state.diagnosis,
        "pending_results": state.pending_results,
        "discharge_condition": state.discharge_condition,
        "medications": state.medications,
        "missing_fields": state.missing_fields,
        "conflicts": state.conflicts
    }

    with open(
        "outputs/final_output.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            final_output,
            f,
            indent=4
        )