from __future__ import annotations

import ctypes
import json

from multilang_cjson._native import _configure, library_available, load_cpp_library, load_library, uses_cpp_bridge


class CJsonNotBuiltError(RuntimeError):
    """Raised when the shared cJSON library has not been built yet."""


def parse_json_text(text: str) -> str:
    """Parse JSON via cJSON in C and return the normalized printed JSON string."""
    lib = load_library()
    if lib is None:
        raise CJsonNotBuiltError(
            "Native libraries are not built. Run scripts/build_native.sh or scripts/build_native.ps1 from the repo root."
        )
    _configure(lib)
    encoded = text.encode("utf-8")
    if uses_cpp_bridge() and lib is load_cpp_library():
        printed = lib.multilang_cpp_normalize_json(encoded)
        if not printed:
            raise ValueError("multilang_cpp_normalize_json failed")
        try:
            return ctypes.string_at(printed).decode("utf-8")
        finally:
            lib.multilang_cpp_free(printed)

    parsed = lib.cJSON_Parse(encoded)
    if not parsed:
        raise ValueError("cJSON_Parse failed")
    try:
        printed = lib.cJSON_Print(parsed)
        if not printed:
            raise ValueError("cJSON_Print failed")
        try:
            return ctypes.string_at(printed).decode("utf-8")
        finally:
            lib.cJSON_free(printed)
    finally:
        lib.cJSON_Delete(parsed)


def parse_json_object(text: str) -> object:
    """Parse JSON using cJSON, then materialize a Python object from the result."""
    return json.loads(parse_json_text(text))