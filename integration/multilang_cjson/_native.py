from __future__ import annotations

import ctypes
import os
import sys
from functools import lru_cache
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _library_candidates() -> list[Path]:
    build = repo_root() / "build"
    lib = build / "lib"
    names = []
    if sys.platform == "win32":
        names = ["cjson.dll", "libcjson.dll"]
    elif sys.platform == "darwin":
        names = ["libcjson.dylib", "libcjson.so"]
    else:
        names = ["libcjson.so", "libcjson.so.1"]
    candidates: list[Path] = []
    for name in names:
        candidates.append(lib / name)
        candidates.append(build / name)
        candidates.append(build / "Release" / name)
        candidates.append(build / "Debug" / name)
    env = os.environ.get("MULTILANG_CJSON_LIBRARY", "").strip()
    if env:
        candidates.insert(0, Path(env))
    return candidates


@lru_cache(maxsize=1)
def load_library() -> ctypes.CDLL | None:
    for path in _library_candidates():
        if path.is_file():
            return ctypes.CDLL(str(path))
    return None


def library_available() -> bool:
    return load_library() is not None


def _configure(lib: ctypes.CDLL) -> None:
    lib.cJSON_Parse.argtypes = [ctypes.c_char_p]
    lib.cJSON_Parse.restype = ctypes.c_void_p
    lib.cJSON_Delete.argtypes = [ctypes.c_void_p]
    lib.cJSON_Delete.restype = None
    lib.cJSON_Print.argtypes = [ctypes.c_void_p]
    lib.cJSON_Print.restype = ctypes.c_char_p
    lib.cJSON_free.argtypes = [ctypes.c_void_p]
    lib.cJSON_free.restype = None