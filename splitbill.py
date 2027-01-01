"""Split a bill between people, in whole cents."""


def split_by_weight(cents: int, weights: list[int]) -> list[int]:
    """Shares in proportion to the weights, for example [2, 1] when one person ate twice as much."""
    if not weights or sum(weights) < 1:
        raise ValueError("need at least one person")
    total = sum(weights)
    return [round(cents * weight / total) for weight in weights]


def split_evenly(cents: int, people: int) -> list[int]:
    """Shares that add up to the bill. The first people pay any cents left over."""
    if people <= 0:
        raise ValueError("need at least one person")
    base = cents // people
    remainder = cents % people
    return [base + 1 if i < remainder else base for i in range(people)]
