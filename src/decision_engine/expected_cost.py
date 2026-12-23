def expected_cost(p, loss, friction):
    if not 0 <= p <= 1:
        raise ValueError(
            "Probability must be between 0 and 1."
        )

    if loss < 0 or friction < 0:
        raise ValueError(
            "Costs cannot be negative."
        )

    if loss + friction == 0:
        raise ValueError(
            "At least one cost must be positive."
        )

    approval_cost = p * loss
    decline_cost = (1 - p) * friction

    threshold = friction / (loss + friction)

    if approval_cost > decline_cost:
        decision = "DECLINE"
    elif approval_cost < decline_cost:
        decision = "APPROVE"
    else:
        decision = "INDIFFERENT"

    return {
        "approval_cost": approval_cost,
        "decline_cost": decline_cost,
        "optimal_threshold": threshold,
        "decision": decision
    }


if __name__ == "__main__":
    result = expected_cost(
        p=0.10,
        loss=1000,
        friction=50
    )

    for key, value in result.items():
        print(f"{key}: {value}")