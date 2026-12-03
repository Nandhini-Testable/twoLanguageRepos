import pytest

from multilang_cjson._native import library_available
from orderlab.platform.cjson_native import load_tier_discounts


@pytest.mark.skipif(not library_available(), reason="native libcjson not built")
def test_orderlab_loads_tier_discounts_via_cjson():
    raw = '{"standard": 0.0, "silver": 0.05, "gold": 0.1}'
    tiers = load_tier_discounts(raw)
    assert tiers["gold"] == 0.1
    assert tiers["silver"] == 0.05