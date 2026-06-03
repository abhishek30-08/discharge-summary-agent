import re


def extract_diagnosis(text):
    """
    Extract diagnosis section
    """

    pattern = r"DIAGNOSIS:(.*?)HISTORY:"

    match = re.search(
        pattern,
        text,
        re.DOTALL | re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return "Diagnosis Not Found"


def extract_pending_results(text):
    """
    Detect pending reports
    """

    pending = []

    if "report awaited" in text.lower():
        pending.append(
            "Urine Culture and Sensitivity Report Awaited"
        )

    if "awaited" in text.lower():
        pending.append(
            "One or more reports are pending review"
        )

    return pending


def extract_discharge_condition(text):
    """
    Extract discharge condition
    """

    pattern = r"CONDITION AT DISCHARGE:(.*?)ADVICE ON DISCHARGE"

    match = re.search(
        pattern,
        text,
        re.DOTALL | re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return "Not Found"


def extract_medications(text):
    """
    Extract medications from OCR text
    """

    medications = []

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        upper_line = line.upper()

        # Medicine keywords
        if (
            "TAB" in upper_line
            or "CAP" in upper_line
            or "SYRUP" in upper_line
            or "INJ" in upper_line
        ):

            # Ignore unwanted OCR noise
            if (
                "NB" in upper_line
                or "DRUGS IN ONLY" in upper_line
                or "CIRCULATION" in upper_line
                or "CAPILLARY REFILL" in upper_line
            ):
                continue

            medications.append(line)

    return medications