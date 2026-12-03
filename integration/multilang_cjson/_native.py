from __future__ import annotations

import ctypes
import os
import sys
from functools import lru_cache
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _library_candidates(base_names: list[str]) -> list[Path]:
    build = repo_root() / "build"
    lib = build / "lib"
    candidates: list[Path] = []
    for name in base_names:
        candidates.append(lib / name)
        candidates.append(build / name)
        candidates.append(build / "Release" / name)
        candidates.append(build / "Debug" / name)
    env = os.environ.get("MULTILANG_CJSON_LIBRARY", "").strip()
    if env:
        candidates.insert(0, Path(env))
    return candidates


def _names(stem: str) -> list[str]:
    if sys.platform == "win32":
        return [f"{stem}.dll", f"lib{stem}.dll"]
    if sys.platform == "darwin":
        return [f"lib{stem}.dylib", f"lib{stem}.so"]
    return [f"lib{stem}.so", f"lib{stem}.so.1"]


@lru_cache(maxsize=1)
def load_cpp_library() -> ctypes.CDLL | None:
    """Preferred path: Python → C++ bridge → cJSON (C)."""
    for path in _library_candidates(_names("multilang_cjson_cpp")):
        if path.is_file():
            return ctypes.CDLL(str(path))
    return None


@lru_cache(maxsize=1)
def load_library() -> ctypes.CDLL | None:
    cpp = load_cpp_library()
    if cpp is not None:
        return cpp
    for path in _library_candidates(_names("cjson")):
        if path.is_file():
            return ctypes.CDLL(str(path))
    return None


def library_available() -> bool:
    return load_library() is not None


def uses_cpp_bridge() -> bool:
    return load_cpp_library() is not None


def _configure(lib: ctypes.CDLL) -> None:
    if uses_cpp_bridge() and lib is load_cpp_library():
        lib.multilang_cpp_normalize_json.argtypes = [ctypes.c_char_p]
        lib.multilang_cpp_normalize_json.restype = ctypes.c_char_p
        lib.multilang_cpp_free.argtypes = [ctypes.c_void_p]
        lib.multilang_cpp_free.restype = None
        return

    lib.cJSON_Parse.argtypes = [ctypes.c_char_p]
    lib.cJSON_Parse.restype = ctypes.c_void_p
    lib.cJSON_Delete.argtypes = [ctypes.c_void_p]
    lib.cJSON_Delete.restype = None
    lib.cJSON_Print.argtypes = [ctypes.c_void_p]
    lib.cJSON_Print.restype = ctypes.c_char_p
    lib.cJSON_free.argtypes = [ctypes.c_void_p]
    lib.cJSON_free.restype = None