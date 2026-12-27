from typing import Any, Callable

class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, tuple[Callable[[dict[str, Any]], Any], tuple[str, ...]]] = {}

    def register(self, name: str, fn: Callable[[dict[str, Any]], Any], required: tuple[str, ...] = ()) -> None:
        self._tools[name] = (fn, tuple(required))

    def call(self, name: str, args: dict[str, Any]) -> Any:
        if name not in self._tools:
            raise KeyError(f'Tool not allowlisted: {name}')
        fn, req = self._tools[name]
        missing = [k for k in req if k not in args]
        if missing:
            raise ValueError(f'Missing required args: {missing}')
        return fn(args)
