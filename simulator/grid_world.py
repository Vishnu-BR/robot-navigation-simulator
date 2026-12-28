from dataclasses import dataclass, field
from typing import Iterable, List, Optional, Set, Tuple


Position = Tuple[int, int]


@dataclass
class GridWorld:
    width: int
    height: int
    start: Optional[Position] = None
    goal: Optional[Position] = None
    obstacles: Set[Position] = field(default_factory=set)

    EMPTY = 0
    OBSTACLE = 1
    START = 2
    GOAL = 3

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Grid width and height must be positive.")

        if self.start is not None:
            self.set_start(self.start)

        if self.goal is not None:
            self.set_goal(self.goal)

        if self.obstacles:
            initial_obstacles = set(self.obstacles)
            self.obstacles.clear()
            self.add_obstacles(initial_obstacles)

    def in_bounds(self, position: Position) -> bool:
        row, column = position
        return 0 <= row < self.height and 0 <= column < self.width

    def set_start(self, position: Position) -> None:
        self._validate_position(position)
        if position == self.goal:
            raise ValueError("Start position cannot be the same as the goal.")
        self.obstacles.discard(position)
        self.start = position

    def set_goal(self, position: Position) -> None:
        self._validate_position(position)
        if position == self.start:
            raise ValueError("Goal position cannot be the same as the start.")
        self.obstacles.discard(position)
        self.goal = position

    def add_obstacle(self, position: Position) -> None:
        self._validate_position(position)
        if position == self.start or position == self.goal:
            raise ValueError("Obstacle cannot be placed on the start or goal.")
        self.obstacles.add(position)

    def add_obstacles(self, positions: Iterable[Position]) -> None:
        for position in positions:
            self.add_obstacle(position)

    def remove_obstacle(self, position: Position) -> None:
        self.obstacles.discard(position)

    def clear_obstacles(self) -> None:
        self.obstacles.clear()

    def is_obstacle(self, position: Position) -> bool:
        return position in self.obstacles

    def is_walkable(self, position: Position) -> bool:
        return self.in_bounds(position) and not self.is_obstacle(position)

    def collides(self, position: Position) -> bool:
        return not self.is_walkable(position)

    def neighbors(self, position: Position) -> List[Position]:
        self._validate_position(position)
        row, column = position
        candidates = [
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1),
        ]
        return [candidate for candidate in candidates if self.is_walkable(candidate)]

    def reset(self) -> None:
        self.start = None
        self.goal = None
        self.clear_obstacles()

    def to_numpy(self):
        import numpy as np

        grid = np.full((self.height, self.width), self.EMPTY, dtype=int)

        for row, column in self.obstacles:
            grid[row, column] = self.OBSTACLE

        if self.start is not None:
            start_row, start_column = self.start
            grid[start_row, start_column] = self.START

        if self.goal is not None:
            goal_row, goal_column = self.goal
            grid[goal_row, goal_column] = self.GOAL

        return grid

    def _validate_position(self, position: Position) -> None:
        if not self.in_bounds(position):
            raise ValueError(f"Position {position} is outside the grid.")
