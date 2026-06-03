def detect_conflicts(state):

    conflicts = []

    diagnosis_text = str(state.diagnosis).upper()

    if (
        "UTI" in diagnosis_text
        and "PYELONEPHRITIS" in diagnosis_text
    ):
        conflicts.append(
            "Possible conflict: UTI and Pyelonephritis both present"
        )

    state.conflicts = conflicts

    return conflicts