import json

import pytest

from multilang_cjson._native import library_available
from multilang_cjson.bridge import parse_json_object, parse_json_text


@pytest.mark.skipif(not library_available(), reason="native libcjson not built")
def test_cjson_roundtrip_object():
    payload = '{"tier":"gold","units":42,"active":true}'
    printed = parse_json_text(payload)
    assert json.loads(printed) == {"tier": "gold", "units": 42, "active": True}


@pytest.mark.skipif(not library_available(), reason="native libcjson not built")
def test_cjson_parse_array():
    assert parse_json_object("[1,2,3]") == [1, 2, 3]