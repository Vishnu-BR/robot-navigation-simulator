import random
from typing import Iterable, Optional, Set, Tuple

from simulator.grid_world import GridWorld, Position


class ObstacleManager:
    def __init__(self, grid_world: GridWorld, random_seed: Optional[int] = None):
        self.grid_world = grid_world
        self.random_generator = random.Random(random_seed)

    def generate_random_static_obstacles(self, count: int) -> Set[Position]:
        if count < 0:
            raise ValueError("Obstacle count cannot be negative.")

        available_positions = self._available_positions()

        if count > len(available_positions):
            raise ValueError("Obstacle count is larger than available empty cells.")

        selected_obstacles = set(self.random_generator.sample(available_positions, count))
        self.grid_world.add_obstacles(selected_obstacles)
        return selected_obstacles

    def add_dynamic_obstacle(
        self,
        position: Position,
        protected_positions: Optional[Iterable[Position]] = None,
    ) -> Position:
        protected = set(protected_positions or [])

        if position in protected:
            raise ValueError("Dynamic obstacle cannot be placed on a protected position.")

        self.grid_world.add_obstacle(position)
        return position

    def add_obstacle_on_path(
        self,
        path: Iterable[Position],
        protected_positions: Optional[Iterable[Position]] = None,
    ) -> Position:
        protected = set(protected_positions or [])

        for position in path:
            if position in protected:
                continue
            if self.grid_world.is_walkable(position):
                return self.add_dynamic_obstacle(position, protected)

        raise ValueError("No valid path position is available for a dynamic obstacle.")

    def _available_positions(self) -> list[Tuple[int, int]]:
        positions = []

        for row in range(self.grid_world.height):
            for column in range(self.grid_world.width):
                position = (row, column)
                if position == self.grid_world.start or position == self.grid_world.goal:
                    continue
                if self.grid_world.is_obstacle(position):
                    continue
                positions.append(position)

        return positions
