import pytest

from splitbill import split_by_weight, split_evenly


def test_it_divides_exactly():
    assert split_evenly(900, 3) == [300, 300, 300]


def test_the_first_people_pay_the_left_over_cents():
    assert split_evenly(1000, 3) == [334, 333, 333]
    assert split_evenly(200, 3) == [67, 67, 66]


def test_nobody():
    with pytest.raises(ValueError):
        split_evenly(100, 0)


def test_someone_who_ate_twice_as_much_pays_twice_as_much():
    assert split_by_weight(900, [2, 1]) == [600, 300]
