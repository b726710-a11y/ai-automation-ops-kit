from typing import Any

class OpLedger:
    def __init__(self) -> None:
        self._ops: dict[str, dict[str, Any]] = {}

    def reserve(self, op_key: str) -> bool:
        if op_key in self._ops:
            return False
        self._ops[op_key] = {'state': 'reserved', 'receipt': None}
        return True

    def confirm(self, op_key: str, receipt: dict[str, Any]) -> None:
        if op_key not in self._ops:
            raise KeyError(op_key)
        self._ops[op_key] = {'state': 'confirmed', 'receipt': dict(receipt)}

    def state(self, op_key: str) -> str | None:
        row = self._ops.get(op_key)
        return row['state'] if row else None
