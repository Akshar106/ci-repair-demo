"""Split a bill between people, in whole cents."""


def split_evenly(cents: int, people: int) -> list[int]:
    """Shares that add up to the bill. The first people pay any cents left over."""
    if people < 1:
        raise ValueError("need at least one person")
    share, left_over = divmod(cents, people)
    return [share + (1 if i < left_over else 0) for i in range(people)]
