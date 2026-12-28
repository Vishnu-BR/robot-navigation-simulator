from typing import Iterable, Optional, Set

from algorithms.search_result import SearchResult
from simulator.grid_world import GridWorld, Position
from simulator.robot import Robot


class Visualizer:
    def __init__(self, cell_size: int = 42, side_panel_width: int = 280):
        import pygame.display
        import pygame.draw
        import pygame.event
        import pygame.font
        import pygame.rect
        import pygame.time
        from pygame.locals import QUIT

        self.display = pygame.display
        self.draw = pygame.draw
        self.event = pygame.event
        self.font = pygame.font
        self.Rect = pygame.rect.Rect
        self.time = pygame.time
        self.quit_event = QUIT
        self.cell_size = cell_size
        self.side_panel_width = side_panel_width
        self.colors = {
            "background": (245, 247, 250),
            "grid_line": (210, 216, 224),
            "empty": (255, 255, 255),
            "obstacle": (42, 48, 56),
            "start": (46, 160, 67),
            "goal": (214, 64, 69),
            "robot": (34, 101, 211),
            "explored": (190, 220, 255),
            "path": (246, 211, 85),
            "text": (30, 35, 42),
            "panel": (234, 238, 244),
        }

    def run(
        self,
        grid_world: GridWorld,
        robot: Robot,
        search_result: SearchResult,
        algorithm_name: str,
        step_delay_ms: int = 180,
    ) -> None:
        screen_width = grid_world.width * self.cell_size + self.side_panel_width
        screen_height = grid_world.height * self.cell_size
        self.display.init()
        self.font.init()
        screen = self.display.set_mode((screen_width, screen_height))
        self.display.set_caption("Autonomous Robot Navigation Simulator")

        clock = self.time.Clock()
        font = self.font.SysFont("arial", 18)
        path_positions = set(search_result.path)
        explored_positions = set(search_result.explored_nodes)
        last_step_at = self.time.get_ticks()
        running = True

        while running:
            for event in self.event.get():
                if event.type == self.quit_event:
                    running = False

            current_time = self.time.get_ticks()
            if (
                robot.status == "moving"
                and current_time - last_step_at >= step_delay_ms
            ):
                robot.step(grid_world)
                last_step_at = current_time

            self._draw(
                screen=screen,
                font=font,
                grid_world=grid_world,
                robot=robot,
                explored_positions=explored_positions,
                path_positions=path_positions,
                search_result=search_result,
                algorithm_name=algorithm_name,
            )
            self.display.flip()
            clock.tick(60)

        self.display.quit()
        self.font.quit()

    def _draw(
        self,
        screen,
        font,
        grid_world: GridWorld,
        robot: Robot,
        explored_positions: Set[Position],
        path_positions: Set[Position],
        search_result: SearchResult,
        algorithm_name: str,
    ) -> None:
        screen.fill(self.colors["background"])
        self._draw_grid(screen, grid_world, explored_positions, path_positions)
        self._draw_robot(screen, robot)
        self._draw_side_panel(screen, font, grid_world, robot, search_result, algorithm_name)

    def _draw_grid(
        self,
        screen,
        grid_world: GridWorld,
        explored_positions: Iterable[Position],
        path_positions: Iterable[Position],
    ) -> None:
        explored_positions = set(explored_positions)
        path_positions = set(path_positions)

        for row in range(grid_world.height):
            for column in range(grid_world.width):
                position = (row, column)
                color = self._cell_color(grid_world, position, explored_positions, path_positions)
                rect = self._cell_rect(position)
                self.draw.rect(screen, color, rect)
                self.draw.rect(screen, self.colors["grid_line"], rect, 1)

    def _cell_color(
        self,
        grid_world: GridWorld,
        position: Position,
        explored_positions: Set[Position],
        path_positions: Set[Position],
    ):
        if position == grid_world.start:
            return self.colors["start"]
        if position == grid_world.goal:
            return self.colors["goal"]
        if grid_world.is_obstacle(position):
            return self.colors["obstacle"]
        if position in path_positions:
            return self.colors["path"]
        if position in explored_positions:
            return self.colors["explored"]
        return self.colors["empty"]

    def _draw_robot(self, screen, robot: Robot) -> None:
        rect = self._cell_rect(robot.position)
        center = rect.center
        radius = max(8, self.cell_size // 3)
        self.draw.circle(screen, self.colors["robot"], center, radius)

    def _draw_side_panel(
        self,
        screen,
        font,
        grid_world: GridWorld,
        robot: Robot,
        search_result: SearchResult,
        algorithm_name: str,
    ) -> None:
        panel_x = grid_world.width * self.cell_size
        panel_rect = self.Rect(
            panel_x,
            0,
            self.side_panel_width,
            grid_world.height * self.cell_size,
        )
        self.draw.rect(screen, self.colors["panel"], panel_rect)

        lines = [
            "Navigation Simulator",
            f"Algorithm: {algorithm_name}",
            f"Status: {robot.status}",
            f"Start: {grid_world.start}",
            f"Goal: {grid_world.goal}",
            f"Robot: {robot.position}",
            f"Path length: {search_result.path_length}",
            f"Explored: {len(search_result.explored_nodes)}",
            f"Runtime: {search_result.runtime_ms:.3f} ms",
            f"Collisions: {robot.collisions}",
            f"Success: {search_result.success}",
        ]

        y = 20
        for line in lines:
            rendered_line = font.render(line, True, self.colors["text"])
            screen.blit(rendered_line, (panel_x + 18, y))
            y += 28

    def _cell_rect(self, position: Position):
        row, column = position
        return self.Rect(
            column * self.cell_size,
            row * self.cell_size,
            self.cell_size,
            self.cell_size,
        )
