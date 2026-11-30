import pytest

from grades import module_status, weighted_average


def test_simple_average():
    assert weighted_average([{"value": 12, "coef": 1}, {"value": 14, "coef": 1}]) == 13


def test_coefficients_are_used():
    # (14*2 + 9*1) / 3 = 12.333... -> 12.33
    assert weighted_average([{"value": 14, "coef": 2}, {"value": 9, "coef": 1}]) == 12.33


def test_default_coefficient_is_one():
    assert weighted_average([{"value": 8}, {"value": 12}]) == 10


def test_empty_list_is_rejected():
    with pytest.raises(ValueError):
        weighted_average([])


@pytest.mark.parametrize("bad", [-1, 20.5, "15", None])
def test_invalid_values_are_rejected(bad):
    with pytest.raises(ValueError):
        weighted_average([{"value": bad, "coef": 1}])


def test_pass_mark_is_inclusive():
    assert module_status(10) == "validated"
    assert module_status(9.99) == "not validated"
