"""The review app shows a question as voided by its id or by its number in the first model."""
from autocorrect.review.data import _void_kind


def _question(key, numbers):
    return {"key": key, "numbers": numbers}


def test_void_by_id_or_by_number_of_the_first_model():
    q = _question("TF_000008", {"1": "42", "2": "6", "3": "3", "4": "14"})
    assert _void_kind(q, ["TF_000008"], []) == "all"
    assert _void_kind(q, ["42"], []) == "all"
    assert _void_kind(q, [], ["42"]) == "nicely"
    # Its number in the other models is another question there
    assert _void_kind(q, ["6", "3", "14"], []) == ""


def test_same_order_in_every_model():
    q = _question("Q3", {"1": "3", "2": "3"})
    assert _void_kind(q, ["3"], []) == "all"
    assert _void_kind(q, ["4"], ["Q3"]) == "nicely"
    assert _void_kind(_question("Q5", {}), ["5"], []) == ""
