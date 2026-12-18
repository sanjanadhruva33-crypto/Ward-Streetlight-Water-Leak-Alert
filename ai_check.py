"""A small rule-based classifier for civic infrastructure complaints."""

import json


def classify_complaint(complaint):
    """Return the issue type, urgency, hazard flag, and action summary."""
    text = complaint.lower()

    # Identify the kind of infrastructure problem from common words.
    if any(word in text for word in ("streetlight", "street light", "lamp", "light pole")):
        issue_type = "Streetlight"
        action = "Inspect the streetlight and repair or replace the faulty unit."
    elif any(word in text for word in ("drain", "sewer", "manhole", "gutter")):
        issue_type = "Drain"
        action = "Inspect and clear the drain; check for overflow or blockage."
    elif any(word in text for word in ("water", "pipe", "pipeline", "leak", "burst")):
        issue_type = "Water Pipeline"
        action = "Locate the leak and arrange a pipeline repair."
    else:
        issue_type = "Other"
        action = "Review the complaint and route it to the appropriate ward team."

    # Treat explicit danger signs as safety hazards.
    hazard_words = (
        "electric", "shock", "sparking", "exposed wire", "traffic",
        "into the road", "across the road", "flood", "flooding", "overflow",
        "burst", "danger", "injury",
    )
    safety_hazard = any(word in text for word in hazard_words)

    # A few plain-language cues set a practical first-pass urgency.
    critical_words = ("life-threatening", "electrocution", "fire", "collapsed", "collapse")
    high_words = ("burst", "flood", "flooding", "overflow", "sparking", "exposed wire", "major leak")
    if any(word in text for word in critical_words):
        urgency = "Critical"
        action = "Dispatch the emergency crew immediately and secure the area."
        safety_hazard = True
    elif safety_hazard or any(word in text for word in high_words):
        urgency = "High"
        action = "Prioritize an urgent site visit and make the area safe."
        safety_hazard = True
    elif any(word in text for word in ("not working", "broken", "no water", "blocked", "clogged")):
        urgency = "Medium"
    else:
        urgency = "Low"

    return {
        "issue_type": issue_type,
        "urgency": urgency,
        "safety_hazard": safety_hazard,
        "action_summary": action,
    }


if __name__ == "__main__":
    sample_complaints = [
        "A streetlight on Park Road is broken and the area is dark.",
        "The drain is overflowing into the road and causing flooding.",
        "There is a small water leak near the community garden.",
    ]

    for complaint in sample_complaints:
        print("Complaint:", complaint)
        print(json.dumps(classify_complaint(complaint), indent=2))
        print()
