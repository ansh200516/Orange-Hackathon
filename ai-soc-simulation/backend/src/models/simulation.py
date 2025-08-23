class Alert:
    def __init__(self, id: int, message: str, severity: str):
        self.id = id
        self.message = message
        self.severity = severity

class Incident:
    def __init__(self, id: int, description: str, status: str):
        self.id = id
        self.description = description
        self.status = status

class Plan:
    def __init__(self, id: int, name: str, steps: list):
        self.id = id
        self.name = name
        self.steps = steps

class EvidenceBundle:
    def __init__(self, id: int, evidence_items: list):
        self.id = id
        self.evidence_items = evidence_items

class Decision:
    def __init__(self, id: int, action: str, rationale: str):
        self.id = id
        self.action = action
        self.rationale = rationale

class Response:
    def __init__(self, id: int, incident_id: int, actions_taken: list):
        self.id = id
        self.incident_id = incident_id
        self.actions_taken = actions_taken

class Feedback:
    def __init__(self, id: int, response_id: int, comments: str):
        self.id = id
        self.response_id = response_id
        self.comments = comments

class Report:
    def __init__(self, id: int, incident_id: int, summary: str):
        self.id = id
        self.incident_id = incident_id
        self.summary = summary