def generate_summary(state):

    summary = f"""
DISCHARGE SUMMARY

Diagnosis:
{state.diagnosis}

Pending Results:
{state.pending_results}

Discharge Condition:
{state.discharge_condition}

Medications:
{state.medications}

Missing Fields:
{state.missing_fields}

Conflicts:
{state.conflicts}
"""

    return summary