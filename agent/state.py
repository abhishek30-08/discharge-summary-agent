class AgentState:

    def __init__(self):

        self.diagnosis = None

        self.pending_results = []

        self.discharge_condition = None

        self.medications = []

        self.missing_fields = []

        self.conflicts = []

        self.trace = []