import random
import time
from typing import Dict, List

from algorithms.search_result import Position, SearchResult


def rrt(
    grid_world,
    start: Position,
    goal: Position,
    max_iterations: int = 2000,
    random_seed: int = 7,
    goal_sample_rate: float = 0.25,
) -> SearchResult:
    started_at = time.perf_counter()
    _validate_search_points(grid_world, start, goal)

    random_generator = random.Random(random_seed)
    tree_nodes = [start]
    tree_set = {start}
    parents: Dict[Position, Position] = {}
    explored_nodes: List[Position] = [start]
    walkable_positions = _walkable_positions(grid_world)

    if start == goal:
        return SearchResult(
            path=[start],
            explored_nodes=explored_nodes,
            runtime_ms=_elapsed_ms(started_at),
            success=True,
        )

    for _ in range(max_iterations):
        sample = _sample_position(
            walkable_positions,
            goal,
            random_generator,
            goal_sample_rate,
        )
        nearest = _nearest_node(tree_nodes, sample)
        new_node = _step_toward(grid_world, nearest, sample, tree_set)

        if new_node is None:
            continue

        parents[new_node] = nearest
        tree_nodes.append(new_node)
        tree_set.add(new_node)
        explored_nodes.append(new_node)

        if new_node == goal:
            return SearchResult(
                path=_reconstruct_path(parents, new_node),
                explored_nodes=explored_nodes,
                runtime_ms=_elapsed_ms(started_at),
                success=True,
            )

        if goal in grid_world.neighbors(new_node):
            parents[goal] = new_node
            explored_nodes.append(goal)
            return SearchResult(
                path=_reconstruct_path(parents, goal),
                explored_nodes=explored_nodes,
                runtime_ms=_elapsed_ms(started_at),
                success=True,
            )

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


def _walkable_positions(grid_world) -> List[Position]:
    positions = []

    for row in range(grid_world.height):
        for column in range(grid_world.width):
            position = (row, column)
            if grid_world.is_walkable(position):
                positions.append(position)

    return positions


def _sample_position(
    walkable_positions: List[Position],
    goal: Position,
    random_generator: random.Random,
    goal_sample_rate: float,
) -> Position:
    if random_generator.random() < goal_sample_rate:
        return goal
    return random_generator.choice(walkable_positions)


def _nearest_node(nodes: List[Position], sample: Position) -> Position:
    return min(nodes, key=lambda node: _manhattan_distance(node, sample))


def _step_toward(
    grid_world,
    nearest: Position,
    sample: Position,
    tree_set: set[Position],
) -> Position | None:
    candidates = grid_world.neighbors(nearest)
    candidates = [candidate for candidate in candidates if candidate not in tree_set]

    if not candidates:
        return None

    return min(candidates, key=lambda candidate: _manhattan_distance(candidate, sample))


def _manhattan_distance(position: Position, goal: Position) -> int:
    row, column = position
    goal_row, goal_column = goal
    return abs(row - goal_row) + abs(column - goal_column)


def _reconstruct_path(
    parents: Dict[Position, Position],
    current: Position,
) -> List[Position]:
    path = [current]

    while current in parents:
        current = parents[current]
        path.append(current)

    path.reverse()
    return path


def _elapsed_ms(started_at: float) -> float:
    return (time.perf_counter() - started_at) * 1000
