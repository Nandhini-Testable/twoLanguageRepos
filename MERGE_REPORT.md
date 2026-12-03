# Multi_Language merge report

## Sources

| Component | Repository | Branch | Commit (shallow) |
|-----------|------------|--------|------------------|
| Python | `Nandhini-Testable/python-corpus-testing-` | `PY_V312_SETUPTOOLS_PIP_MICRO_130_METRICS` | `75ddcba1` |
| C/C++ | `Prathikshatestable/cjson-ccpp-golden` | `master` | (imported at merge time) |

## Repository model (unified monorepo)

Source trees stay in **separate top-level folders** so paths and build files from each import are never overwritten. **Root-level integration** ties them into one buildable Python + C + C++ stack:

| Path | Role |
|------|------|
| `python-corpus/` | Full Python corpus (~135 tracked files), own infra/tests/config |
| `cjson-ccpp-golden/` | Upstream cJSON (~223 tracked files), own CMake/Makefile |
| `CMakeLists.txt`, `Makefile`, `pyproject.toml` | **Root** native + Python orchestration |
| `integration/` | **ctypes** bindings + **C++ bridge** (`integration/cpp/`) |
| `scripts/build_native.*` | Build into `cmake-out/` (`libcjson` + `libmultilang_cjson_cpp`) |
| `dataset.json` (repo root) | Single answer key covering **Python** (`components.python`) and **C/C++** (`components.ccpp`) |
| `.github/workflows/ci.yml` | CI: build native libs, integration tests, corpus tests, upstream cJSON tests |

**Runtime call chain:** Python (`multilang_cjson`, OrderLab `cjson_native.py`) → **ctypes** → **`libmultilang_cjson_cpp`** (C++) → **cJSON** (C).

**Default git branch:** `PY_C_CPP` (replaces `Python_C/CPP`, which used a `/` and broke URL/clone-by-branch tooling).

## Duplicate analysis (pre-merge, flat path comparison)

Compared every relative file path between the two trees:

| Finding | Count |
|---------|------:|
| Overlapping relative paths | 1 |
| Exact content duplicates (same SHA-256) | 0 |
| Same path, different content | 1 (`README.md`) |

No exact duplicate files were removed. Each original README remains under its subtree (`python-corpus/README.md`, `cjson-ccpp-golden/README.md`).

## Post-merge verification

- Python corpus files remain under `python-corpus/` (layout preserved).
- cJSON golden files remain under `cjson-ccpp-golden/` (layout preserved).
- Root `integration/` and `integration/cpp/` provide cross-language glue not present in either source repo alone.
- CI proves build + `pytest` integration on `ubuntu-latest` when Actions is enabled on `PY_C_CPP`.

## C++ in this repository

cJSON itself is C (`.c` / `.h`). **C++ coverage** comes from `integration/cpp/cjson_cpp_bridge.cpp`, which wraps cJSON behind a stable C ABI for Python. That is the intentional C++ surface for tooling and coverage, in addition to the vendored C library under `cjson-ccpp-golden/`.