import json

import pytest

from multilang_cjson._native import library_available, uses_cpp_bridge
from multilang_cjson.bridge import parse_json_object


@pytest.mark.skipif(not library_available(), reason="native libraries not built")
def test_python_calls_c_through_cpp_bridge():
    assert uses_cpp_bridge(), "expected libmultilang_cjson_cpp to be built and preferred"
    data = parse_json_object('{"stack":["python","cpp","c"]}')
    assert data["stack"] == ["python", "cpp", "c"]


@pytest.mark.skipif(not library_available(), reason="native libraries not built")
def test_cpp_bridge_normalizes_numbers():
    assert json.loads(
        json.dumps(parse_json_object('{"x":1.0,"y":2}'))
    ) == {"x": 1.0, "y": 2}