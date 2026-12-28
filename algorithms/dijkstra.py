import heapq
import time
from typing import Dict, List

from algorithms.search_result import Position, SearchResult


def dijkstra(grid_world, start: Position, goal: Position) -> SearchResult:
    started_at = time.perf_counter()
    _validate_search_points(grid_world, start, goal)

    open_set = [(0, start)]
    came_from: Dict[Position, Position] = {}
    cost_from_start = {start: 0}
    explored_nodes: List[Position] = []
    visited = set()

    while open_set:
        current_cost, current = heapq.heappop(open_set)

        if current in visited:
            continue

        visited.add(current)
        explored_nodes.append(current)

        if current == goal:
            return SearchResult(
                path=_reconstruct_path(came_from, current),
                explored_nodes=explored_nodes,
                runtime_ms=_elapsed_ms(started_at),
                success=True,
            )

        for neighbor in grid_world.neighbors(current):
            new_cost = current_cost + 1

            if new_cost >= cost_from_start.get(neighbor, float("inf")):
                continue

            cost_from_start[neighbor] = new_cost
            came_from[neighbor] = current
            heapq.heappush(open_set, (new_cost, neighbor))

    return SearchResult(
        path=[],
        explored_nodes=explored_nodes,
        runtime_ms=_elapsed_ms(started_at),
        success=False,
    )


def _validate_search_points(grid_world, start: Position, goal: Position) -> None:
    if not grid_world.is_walkable(start):
        raise ValueError("Start position must be inside the grid and walkable.")
    if not grid_world.is_walkable(goal):
        raise ValueError("Goal position must be inside the grid and walkable.")


def _reconstruct_path(
    came_from: Dict[Position, Position],
    current: Position,
) -> List[Position]:
    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path


def _elapsed_ms(started_at: float) -> float:
    return (time.perf_counter() - started_at) * 1000
