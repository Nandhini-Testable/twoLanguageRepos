"""Python bindings to the cJSON library (built from cjson-ccpp-golden)."""

from multilang_cjson.bridge import parse_json_object, parse_json_text

__all__ = ["parse_json_object", "parse_json_text"]