

PASS_MARK = 10.0   # a module is validated with an average of at least 10/20


def weighted_average(grades):
    """Weighted average of grades out of 20, rounded to 2 decimals.

    grades: list of {"value": float between 0 and 20, "coef": positive number}
    """
    if not grades:
        raise ValueError("at least one grade is required")
    total, coefs = 0.0, 0.0
    for g in grades:
        value, coef = g.get("value"), g.get("coef", 1)
        if not isinstance(value, (int, float)) or not 0 <= value <= 20:
            raise ValueError(f"invalid grade value: {value!r} (expected 0..20)")
        if not isinstance(coef, (int, float)) or coef <= 0:
            raise ValueError(f"invalid coefficient: {coef!r} (expected > 0)")
        total += value * coef
        coefs += coef
    return round(total / coefs, 2)


def module_status(average):
    """'validated' if the average reaches the pass mark, else 'not validated'."""
    return "validated" if average >= PASS_MARK else "not validated"
