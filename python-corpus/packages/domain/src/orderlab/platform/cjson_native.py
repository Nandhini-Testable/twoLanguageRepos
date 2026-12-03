"""Load pricing-related JSON through the native cJSON library (ctypes)."""

from __future__ import annotations

from typing import Mapping

from multilang_cjson.bridge import parse_json_object


def load_tier_discounts(raw: str) -> Mapping[str, float]:
    """Parse tier discount JSON using cJSON, then return a mapping of tier -> rate."""
    doc = parse_json_object(raw)
    if not isinstance(doc, dict):
        raise TypeError("expected JSON object for tier discounts")
    out: dict[str, float] = {}
    for key, value in doc.items():
        out[str(key)] = float(value)
    return out