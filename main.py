import argparse
import csv
import os
from pathlib import Path

from algorithms.astar import astar
from algorithms.dijkstra import dijkstra
from algorithms.rrt import rrt
from simulator.grid_world import GridWorld
from simulator.obstacles import ObstacleManager
from simulator.robot import Robot
from simulator.visualizer import Visualizer


RESULTS_DIR = Path("results")
COMPARISON_TABLE_PATH = RESULTS_DIR / "comparison_table.csv"
PATH_LENGTH_GRAPH_PATH = RESULTS_DIR / "path_length_graph.png"
SUCCESS_RATE_GRAPH_PATH = RESULTS_DIR / "success_rate_graph.png"
VERSION1_COMPARISON_TABLE_PATH = RESULTS_DIR / "version1_comparison_table.csv"
VERSION1_PATH_LENGTH_GRAPH_PATH = RESULTS_DIR / "version1_path_length_graph.png"
VERSION1_SUCCESS_RATE_GRAPH_PATH = RESULTS_DIR / "version1_success_rate_graph.png"
STATIC_SCENARIO_NAME = "static_random_seed_7"
DYNAMIC_SCENARIO_NAME = "dynamic_blocked_path_seed_7"


def main():
    args = parse_args()
    print("Autonomous Robot Navigation Simulator")
    if args.version1_demo:
        print("Mode: Version 1 demo")
        if args.visual_algorithm == "rrt":
            args.visual_algorithm = "astar"
            print("RRT is outside Version 1, so visual algorithm was changed to A*.")

    grid_world = GridWorld(width=10, height=8)
    grid_world.set_start((0, 0))
    grid_world.set_goal((7, 9))

    obstacle_manager = ObstacleManager(grid_world, random_seed=7)
    obstacle_manager.generate_random_static_obstacles(count=12)

    print(f"Grid size: {grid_world.height} rows x {grid_world.width} columns")
    print(f"Start: {grid_world.start}")
    print(f"Goal: {grid_world.goal}")
    print(f"Static obstacles: {len(grid_world.obstacles)}")
    print(f"Start neighbors: {grid_world.neighbors(grid_world.start)}")

    comparison_rows = []
    visual_result = None
    visual_algorithm_name = None
    algorithms = [("A*", astar), ("Dijkstra", dijkstra)]

    if not args.version1_demo:
        algorithms.append(("RRT", rrt))

    for algorithm_name, algorithm in algorithms:
        result = algorithm(grid_world, grid_world.start, grid_world.goal)
        if algorithm_name.lower().replace("*", "star") == args.visual_algorithm:
            visual_result = result
            visual_algorithm_name = algorithm_name
        print(
            f"{algorithm_name}: success={result.success}, "
            f"path_length={result.path_length}, "
            f"nodes_explored={len(result.explored_nodes)}, "
            f"runtime_ms={result.runtime_ms:.3f}"
        )
        comparison_rows.append(build_metric_row(algorithm_name, STATIC_SCENARIO_NAME, result))

    if not args.version1_demo:
        dynamic_row = run_dynamic_replanning_demo()
        comparison_rows.append(dynamic_row)

    output_paths = result_paths_for_mode(args.version1_demo)
    save_comparison_table(comparison_rows, output_paths["comparison_table"])
    generate_comparison_graphs(
        comparison_rows,
        output_paths["path_length_graph"],
        output_paths["success_rate_graph"],
    )
    print(f"Saved comparison table: {output_paths['comparison_table']}")
    print(f"Saved path length graph: {output_paths['path_length_graph']}")
    print(f"Saved success rate graph: {output_paths['success_rate_graph']}")

    if args.no_visual:
        print("Visualization skipped because --no-visual was provided.")
        return

    if visual_result is None or not visual_result.success:
        print(f"Visualization skipped because {args.visual_algorithm} did not find a path.")
        return

    robot = Robot(position=grid_world.start)
    robot.set_path(visual_result.path)

    try:
        visualizer = Visualizer()
        visualizer.run(
            grid_world=grid_world,
            robot=robot,
            search_result=visual_result,
            algorithm_name=visual_algorithm_name,
        )
    except ModuleNotFoundError as error:
        if error.name != "pygame":
            raise
        print("Pygame is not installed. Run `python3 -m pip install -r requirements.txt`.")
    except Exception as error:
        print(f"Visualization could not start: {error}")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Autonomous Robot Navigation Simulator"
    )
    parser.add_argument(
        "--no-visual",
        action="store_true",
        help="Run path planning, metrics, and graph generation without opening Pygame.",
    )
    parser.add_argument(
        "--visual-algorithm",
        choices=["astar", "dijkstra", "rrt"],
        default="astar",
        help="Choose which algorithm to visualize in Pygame.",
    )
    parser.add_argument(
        "--version1-demo",
        action="store_true",
        help="Run only the Version 1 demo scope: A*, Dijkstra, static obstacles, and robot movement.",
    )
    return parser.parse_args()


def result_paths_for_mode(version1_demo):
    if version1_demo:
        return {
            "comparison_table": VERSION1_COMPARISON_TABLE_PATH,
            "path_length_graph": VERSION1_PATH_LENGTH_GRAPH_PATH,
            "success_rate_graph": VERSION1_SUCCESS_RATE_GRAPH_PATH,
        }

    return {
        "comparison_table": COMPARISON_TABLE_PATH,
        "path_length_graph": PATH_LENGTH_GRAPH_PATH,
        "success_rate_graph": SUCCESS_RATE_GRAPH_PATH,
    }


def build_metric_row(
    algorithm_name,
    scenario_name,
    result,
    collisions=0,
    replans=0,
    path_length=None,
):
    return {
        "algorithm": algorithm_name,
        "scenario": scenario_name,
        "path_length": result.path_length if path_length is None else path_length,
        "runtime_ms": round(result.runtime_ms, 3),
        "nodes_explored": len(result.explored_nodes),
        "collisions": collisions,
        "replans": replans,
        "success": result.success,
    }


def run_dynamic_replanning_demo():
    grid_world = GridWorld(width=10, height=8)
    grid_world.set_start((0, 0))
    grid_world.set_goal((7, 9))

    obstacle_manager = ObstacleManager(grid_world, random_seed=7)
    obstacle_manager.generate_random_static_obstacles(count=12)

    initial_result = astar(grid_world, grid_world.start, grid_world.goal)
    robot = Robot(position=grid_world.start)
    robot.set_path(initial_result.path)

    steps_before_block = 3
    total_path_length = 0
    replans = 0
    dynamic_obstacle = None

    for _ in range(steps_before_block):
        if robot.step(grid_world):
            total_path_length += 1

    if initial_result.success:
        dynamic_obstacle = obstacle_manager.add_obstacle_on_path(
            robot.remaining_path(),
            protected_positions={robot.position, grid_world.start, grid_world.goal},
        )

    if robot.is_path_blocked(grid_world):
        robot.status = "replanning"
        replanned_result = astar(grid_world, robot.position, grid_world.goal)
        replans += 1

        if replanned_result.success:
            robot.set_path(replanned_result.path)
            while robot.step(grid_world):
                total_path_length += 1
        else:
            robot.set_path([])
    else:
        replanned_result = initial_result

    print(
        "Dynamic A*: "
        f"blocked_at={dynamic_obstacle}, "
        f"success={robot.has_reached_goal(grid_world)}, "
        f"path_length={total_path_length}, "
        f"collisions={robot.collisions}, "
        f"replans={replans}"
    )

    return build_metric_row(
        algorithm_name="A*",
        scenario_name=DYNAMIC_SCENARIO_NAME,
        result=replanned_result,
        collisions=robot.collisions,
        replans=replans,
        path_length=total_path_length,
    )


def save_comparison_table(rows, output_path):
    RESULTS_DIR.mkdir(exist_ok=True)
    fieldnames = [
        "algorithm",
        "scenario",
        "path_length",
        "runtime_ms",
        "nodes_explored",
        "collisions",
        "replans",
        "success",
    ]

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def generate_comparison_graphs(rows, path_length_output_path, success_rate_output_path):
    os.environ.setdefault("MPLCONFIGDIR", str(Path(".matplotlib-cache").resolve()))
    os.environ.setdefault("XDG_CACHE_HOME", str(Path(".cache").resolve()))
    Path(os.environ["MPLCONFIGDIR"]).mkdir(exist_ok=True)
    Path(os.environ["XDG_CACHE_HOME"]).mkdir(exist_ok=True)

    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels = [_graph_label(row) for row in rows]
    path_lengths = [row["path_length"] for row in rows]
    success_rates = [100 if row["success"] else 0 for row in rows]

    _save_bar_chart(
        plt=plt,
        labels=labels,
        values=path_lengths,
        title="Path Length by Scenario",
        ylabel="Path length",
        output_path=path_length_output_path,
    )
    _save_bar_chart(
        plt=plt,
        labels=labels,
        values=success_rates,
        title="Success Rate by Scenario",
        ylabel="Success rate (%)",
        output_path=success_rate_output_path,
        ylim=(0, 110),
    )


def _graph_label(row):
    if row["scenario"] == STATIC_SCENARIO_NAME:
        return f"{row['algorithm']}\nstatic"
    if row["scenario"] == DYNAMIC_SCENARIO_NAME:
        return f"{row['algorithm']}\ndynamic"
    return f"{row['algorithm']}\n{row['scenario']}"


def _save_bar_chart(plt, labels, values, title, ylabel, output_path, ylim=None):
    figure, axis = plt.subplots(figsize=(7, 4))
    colors = ["#2563eb", "#16a34a", "#f97316", "#7c3aed"]
    bars = axis.bar(labels, values, color=colors[: len(values)])
    axis.set_title(title)
    axis.set_ylabel(ylabel)
    if ylim is not None:
        axis.set_ylim(*ylim)

    for bar, value in zip(bars, values):
        axis.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            str(value),
            ha="center",
            va="bottom",
        )

    figure.tight_layout()
    figure.savefig(output_path, dpi=160)
    plt.close(figure)


if __name__ == "__main__":
    main()
