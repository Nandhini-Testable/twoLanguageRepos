#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/cmake-out"
cmake -S "$ROOT" -B "$OUT" -DCMAKE_BUILD_TYPE=Release
cmake --build "$OUT" --config Release --target cjson multilang_cjson_cpp
echo "Built libcjson and libmultilang_cjson_cpp under $OUT/lib"