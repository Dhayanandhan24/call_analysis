from typing import TypedDict

class CallAnalysis(TypedDict):
    intent: str
    issue_resolution_percent: int
    churn_risk_percent: int
    escalation_risk_percent: int
    agent_performance_score: int
    agent_feedback: str
