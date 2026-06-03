def check_missing_fields(state):

    missing = []

    if not state.diagnosis:
        missing.append("Diagnosis")

    if not state.discharge_condition:
        missing.append("Discharge Condition")

    if not state.medications:
        missing.append("Medications")

    if not state.pending_results:
        missing.append("Pending Results")

    state.missing_fields = missing

    return missing