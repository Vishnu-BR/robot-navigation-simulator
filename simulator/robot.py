from dataclasses import dataclass, field
from typing import List, Optional

from simulator.grid_world import GridWorld, Position


@dataclass
class Robot:
    position: Position
    path: List[Position] = field(default_factory=list)
    path_index: int = 0
    collisions: int = 0
    status: str = "idle"

    def set_path(self, path: List[Position]) -> None:
        self.path = path
        self.path_index = 0

        if not path:
            self.status = "failed"
            return

        self.position = path[0]
        self.status = "moving"

    def next_position(self) -> Optional[Position]:
        next_index = self.path_index + 1

        if next_index >= len(self.path):
            return None

        return self.path[next_index]

    def remaining_path(self) -> List[Position]:
        return self.path[self.path_index + 1 :]

    def is_path_blocked(self, grid_world: GridWorld) -> bool:
        return any(grid_world.collides(position) for position in self.remaining_path())

    def step(self, grid_world: GridWorld) -> bool:
        next_position = self.next_position()

        if next_position is None:
            self.status = "reached_goal"
            return False

        if grid_world.collides(next_position):
            self.collisions += 1
            self.status = "blocked"
            return False

        self.path_index += 1
        self.position = next_position

        if self.position == grid_world.goal:
            self.status = "reached_goal"
        else:
            self.status = "moving"

        return True

    def has_reached_goal(self, grid_world: GridWorld) -> bool:
        return self.position == grid_world.goal
