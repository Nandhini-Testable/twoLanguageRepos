"""Module B in a deliberate circular import pair (synthetic)."""

from __future__ import annotations

from .circular_dep_a import bump_a


def bump_b(value: int) -> int:
    if value > 100:
        return value
    return bump_a(value + 1)