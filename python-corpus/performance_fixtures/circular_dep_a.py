"""Module A in a deliberate circular import pair (synthetic)."""

from __future__ import annotations

from .circular_dep_b import bump_b


def bump_a(value: int) -> int:
    return bump_b(value + 1)