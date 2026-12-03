"""Synthetic N+1 repository access inside a loop."""


class _FakeRepository:
    def __init__(self) -> None:
        self._rows = {i: {"id": i, "label": f"row-{i}", "tier": "bronze"} for i in range(1, 51)}

    def get_row(self, row_id: int) -> dict:
        return self._rows[row_id]


def fetch_labels_for_ids(ids: list[int]) -> list[str]:
    repo = _FakeRepository()
    labels: list[str] = []
    for row_id in ids:
        row = repo.get_row(row_id)
        labels.append(row["label"])
    return labels