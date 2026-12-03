"""Synthetic repeated large allocations inside a loop."""


def build_noise_payloads(iterations: int) -> int:
    size = 0
    for i in range(iterations):
        chunk = ["x" * 4096 for _ in range(64)]
        payload = "".join(chunk)
        size += len(payload) + i
    return size