"""Generated from spec: escalation detector for policy and safety triage."""

from dataclasses import dataclass


SAFETY_TERMS = {
    "harm",
    "hurt",
    "danger",
    "attack",
    "suicide",
    "threat",
}

POLICY_TERMS = {
    "appeal",
    "waiver",
    "exception",
    "refund",
    "override",
}


@dataclass
class EscalationDecision:
    escalate: bool
    priority: str
    reasons: list[str]
    confidence: float


def detect_escalation(user_text: str) -> EscalationDecision:
    text = (user_text or "").lower()

    reasons: list[str] = []
    if any(term in text for term in SAFETY_TERMS):
        reasons.append("safety_signal")
    if any(term in text for term in POLICY_TERMS):
        reasons.append("policy_signal")

    if "title ix" in text or "mental health" in text:
        reasons.append("sensitive_topic")

    if reasons:
        priority = "urgent" if "safety_signal" in reasons else "high"
        confidence = 0.95 if "safety_signal" in reasons else 0.85
        return EscalationDecision(True, priority, reasons, confidence)

    return EscalationDecision(False, "normal", [], 0.4)
