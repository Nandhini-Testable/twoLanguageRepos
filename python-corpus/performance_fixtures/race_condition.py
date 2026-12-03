"""Synthetic shared counter mutated from threads without locking."""

from __future__ import annotations

import threading

_SHARED: dict[str, int] = {"count": 0}


def unsafe_increment(times: int, workers: int = 4) -> int:
    def worker() -> None:
        for _ in range(times):
            current = _SHARED["count"]
            _SHARED["count"] = current + 1

    threads = [threading.Thread(target=worker) for _ in range(workers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return _SHARED["count"]