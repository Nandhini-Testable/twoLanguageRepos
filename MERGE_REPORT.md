# Multi_Language merge report

## Sources

| Component | Repository | Branch | Commit (shallow) |
|-----------|------------|--------|------------------|
| Python | `Nandhini-Testable/python-corpus-testing-` | `PY_V312_SETUPTOOLS_PIP_MICRO_130_METRICS` | `75ddcba1` |
| C/C++ | `Prathikshatestable/cjson-ccpp-golden` | `master` | (imported at merge time) |

## Layout

Both codebases are kept as **sibling top-level directories** so nothing is overwritten:

- `python-corpus/` — full Python corpus (135 tracked files)
- `cjson-ccpp-golden/` — full cJSON C/C++ golden project (223 tracked files)

## Duplicate analysis (pre-merge, flat path comparison)

Compared every relative file path between the two trees:

| Finding | Count |
|---------|------:|
| Overlapping relative paths | 1 |
| Exact content duplicates (same SHA-256) | 0 |
| Same path, different content | 1 (`README.md`) |

No exact duplicate files were removed. The two root `README.md` files are different; each original README is preserved inside its respective subdirectory (`python-corpus/README.md`, `cjson-ccpp-golden/README.md`).

## Post-merge verification

- All Python corpus files live under `python-corpus/` unchanged except `.git`.
- All cJSON golden files live under `cjson-ccpp-golden/` unchanged except `.git`.
- No shared `infra/` or `tests/` collision at repository root (each tree keeps its own).