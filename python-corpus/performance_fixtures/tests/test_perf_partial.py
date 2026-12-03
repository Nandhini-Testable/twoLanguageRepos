"""Partial coverage only — several performance fixtures intentionally untested."""

import pytest

from performance_fixtures.high_complexity import route_shipment
from performance_fixtures.n_plus_one import fetch_labels_for_ids


def test_n_plus_one_returns_expected_labels():
    assert fetch_labels_for_ids([1, 2, 3]) == ["row-1", "row-2", "row-3"]


def test_route_shipment_domestic_parcel():
    assert route_shipment(10.0, False, False, False, False, False) == "domestic-parcel"


@pytest.mark.skip(reason="race_condition and allocation fixtures left untested for partial coverage")
def test_race_condition_skipped_placeholder():
    assert True