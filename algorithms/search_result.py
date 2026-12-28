from dataclasses import dataclass
from typing import List, Tuple


Position = Tuple[int, int]


@dataclass
class SearchResult:
    path: List[Position]
    explored_nodes: List[Position]
    runtime_ms: float
    success: bool

    @property
    def path_length(self) -> int:
        if not self.path:
            return 0
        return len(self.path) - 1

