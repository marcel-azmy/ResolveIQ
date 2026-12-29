def calculate_priority(impact: str | None, urgency: str | None) -> str:
    """Apply the matrix in docs/project_definition.md.
    Return "unknown" if either value is missing."""
    MATRIX = {
        ("low", "low"): "P3",
        ("low", "medium"): "P3",
        ("low", "high"): "P2",
        ("medium", "low"): "P3",
        ("medium", "medium"): "P2",
        ("medium", "high"): "P1",
        ("high", "low"): "P2",
        ("high", "medium"): "P1",
        ("high", "high"): "P1",
    }

    return MATRIX.get((impact, urgency), "unknown")
