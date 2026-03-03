def compute_win_probability(fighterA, fighterB):
    """
    Simple heuristic predictor based on health difference.
    """
    diff = fighterA.health - fighterB.health
    prob = 50 + diff * 0.5

    # clamp between 0 and 100
    prob = max(0, min(100, prob))
    return prob