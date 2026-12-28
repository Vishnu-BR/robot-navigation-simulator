# Implementation Log

This file records what was actually completed during each project step.

The frozen master plan is in `PROJECT_PLAN.md`. Future plan changes go in `PLAN_CHANGES.md`. This file is only for implementation progress.

## Step 1: Project scaffold

### Status
Completed.

### What was done
- Created the main project files:
  - `README.md`
  - `requirements.txt`
  - `main.py`
- Created the simulator package folder:
  - `simulator/grid_world.py`
  - `simulator/robot.py`
  - `simulator/obstacles.py`
  - `simulator/visualizer.py`
- Created the algorithms package folder:
  - `algorithms/astar.py`
  - `algorithms/dijkstra.py`
  - `algorithms/rrt.py`
  - `algorithms/rl_agent.py`
- Created the results folder:
  - `results/comparison_table.csv`
- Created the demos folder:
  - `demos/demo_video_link.txt`
- Created the report folder:
  - `report/technical_writeup.md`
- Added the required README section structure.
- Added initial Python placeholders for the simulator and algorithm modules.
- Added base dependencies to `requirements.txt`:
  - `pygame`
  - `numpy`
  - `matplotlib`
- Added the CSV header for future algorithm comparison results.
- Added the technical writeup section structure.

### Verification
- Checked that the expected project files exist.
- Ran `python3 main.py` successfully.

### Notes
- The `python` command was not available on this machine.
- The project currently runs with `python3 main.py`.
- No algorithm logic has been implemented yet.

## Step 2: Static grid world

### Status
Completed.

### What was done
- Implemented `GridWorld` in `simulator/grid_world.py`.
- Added grid width and height validation.
- Added start and goal position handling.
- Added obstacle storage with a set of `(row, column)` positions.
- Added static obstacle insertion and removal.
- Added grid reset behavior.
- Added in-bounds checks.
- Added walkability checks.
- Added collision checks through `collides()`.
- Added four-direction neighbor generation for future path planning.
- Added `to_numpy()` conversion for later visualization, metrics, or debugging.
- Implemented `ObstacleManager` in `simulator/obstacles.py`.
- Added random static obstacle generation.
- Prevented random obstacles from being placed on the start or goal.
- Updated `main.py` to create a sample grid, start, goal, and static obstacles.

### Verification
- Ran `python3 main.py` successfully.
- Ran a grid sanity check for bounds, walkability, collisions, and neighbors.
- Ran an obstacle generation sanity check.

### Notes
- `numpy` is listed in `requirements.txt`, but it is not installed in the current environment.
- `GridWorld` now imports NumPy only inside `to_numpy()` so the project can still run before dependencies are installed.
- Algorithm logic has not been implemented yet.

## Step 3: A* and Dijkstra

### Status
Completed.

### What was done
- Added `SearchResult` in `algorithms/search_result.py`.
- Implemented A* in `algorithms/astar.py`.
- Implemented Dijkstra in `algorithms/dijkstra.py`.
- Both algorithms now return:
  - path
  - explored nodes
  - runtime in milliseconds
  - success or failure
- Added `path_length` as a computed property on `SearchResult`.
- Added validation that start and goal positions are walkable.
- Added Manhattan distance heuristic for A*.
- Updated `main.py` to run A* and Dijkstra on the sample grid.
- Updated `main.py` to print success, path length, explored nodes, and runtime.

### Verification
- Ran `python3 main.py` successfully.
- Verified A* and Dijkstra find valid paths when a path exists.
- Verified generated paths start at the start position and end at the goal.
- Verified generated paths do not cross obstacles.
- Verified A* and Dijkstra return failure with an empty path when no path exists.

### Notes
- A* and Dijkstra currently use four-direction grid movement.
- All movement costs are currently `1`.
- Weighted terrain is not part of the current plan.

## Step 4: Pygame visualization

### Status
Implementation completed. Visual window launch is pending Pygame installation in the local environment.

### What was done
- Implemented `Robot` in `simulator/robot.py`.
- Added robot path storage.
- Added one-step robot movement.
- Added robot status tracking.
- Added blocked movement and collision counting.
- Added goal-reached detection.
- Implemented `Visualizer` in `simulator/visualizer.py`.
- Added Pygame grid drawing.
- Added drawing for start, goal, robot, obstacles, explored nodes, and final path.
- Added a side metrics panel.
- Added animation that moves the robot along the planned path.
- Updated `main.py` to run A* and open the visualizer when Pygame is available.
- Added graceful handling when Pygame is not installed.

### Verification
- Ran `python3 main.py` successfully.
- Verified the app does not crash when Pygame is missing.
- Verified robot step-by-step movement with a path.
- Verified robot reaches the goal state.
- Ran Python compile checks on the updated modules.

### Notes
- Dependencies were installed into a local `.venv` after Step 4.
- The visualizer smoke test passes with Pygame using a dummy video driver.
- To launch the visual simulator, run `.venv/bin/python main.py`.
- The visual window itself still needs manual inspection on the desktop.

## Dependency setup

### Status
Completed.

### What was done
- Tried installing dependencies with system `pip`.
- System install was blocked because the Python environment is externally managed.
- Created a local virtual environment at `.venv`.
- Installed all dependencies from `requirements.txt` into `.venv`:
  - `pygame`
  - `numpy`
  - `matplotlib`
- Added `.gitignore` so `.venv`, Python cache files, and local cache folders are not committed.

### Verification
- Verified NumPy grid conversion works.
- Verified Matplotlib imports.
- Verified Pygame submodules import.
- Verified `Visualizer` initializes.
- Ran an automated visualizer smoke test with a dummy video driver.

### Notes
- Full `import pygame` hangs on this Python 3.14 environment, so `simulator/visualizer.py` uses the specific Pygame submodules it needs.
- Use `.venv/bin/python main.py` instead of `python3 main.py` when running with installed dependencies.

## Step 5: Metrics and comparison

### Status
Completed.

### What was done
- Added metric row generation in `main.py`.
- Added CSV output for algorithm comparison.
- Added graph generation with Matplotlib.
- Generated `results/comparison_table.csv`.
- Generated `results/path_length_graph.png`.
- Generated `results/success_rate_graph.png`.
- Added `--no-visual` mode so metrics can run without opening the Pygame window.
- Added local Matplotlib cache folders to `.gitignore`.

### Verification
- Ran `.venv/bin/python main.py --no-visual` successfully.
- Verified the comparison table contains A* and Dijkstra rows.
- Verified path length, runtime, explored nodes, collisions, replans, and success are saved.
- Opened `results/path_length_graph.png` and confirmed it renders correctly.
- Opened `results/success_rate_graph.png` and confirmed it renders correctly.

### Notes
- Collision and replanning counts are currently `0` because dynamic obstacles start in Step 6.
- Success rate is currently based on the single static scenario run.

## Step 6: Dynamic obstacles and replanning

### Status
Completed.

### What was done
- Added dynamic obstacle placement in `simulator/obstacles.py`.
- Added obstacle placement on the robot's remaining path.
- Added protected positions so dynamic obstacles are not placed on the robot, start, or goal.
- Added robot remaining-path tracking in `simulator/robot.py`.
- Added robot blocked-path detection in `simulator/robot.py`.
- Added a dynamic A* replanning scenario in `main.py`.
- The dynamic scenario moves the robot, places an obstacle on the future path, detects the blocked path, replans from the current robot position, and continues to the goal.
- Added dynamic scenario metrics to `results/comparison_table.csv`.
- Regenerated `results/path_length_graph.png` with the dynamic scenario.
- Regenerated `results/success_rate_graph.png` with the dynamic scenario.

### Verification
- Ran `.venv/bin/python main.py --no-visual` successfully.
- Verified the dynamic obstacle is placed on the active future path.
- Verified the robot detects the blocked path.
- Verified the robot can stop instead of blindly continuing.
- Verified replanning runs from the robot's current position.
- Verified the dynamic run reaches the goal.
- Verified the dynamic row is saved to the comparison CSV.
- Verified both result graphs render correctly.

### Notes
- The first dynamic scenario uses A* for replanning.
- The dynamic run currently reports `replans=1`.
- The dynamic run currently reports `collisions=0` because the robot detects the blocked path before attempting to move into the obstacle.
- RRT is still not implemented; it starts in Step 7.

## Step 7: RRT

### Status
Completed.

### What was done
- Implemented grid-adapted RRT in `algorithms/rrt.py`.
- RRT now returns the same `SearchResult` format as A* and Dijkstra.
- RRT tracks explored tree nodes for visualization.
- Added deterministic sampling with a random seed.
- Added goal-biased sampling so the planner regularly attempts to grow toward the goal.
- Added RRT to the static algorithm comparison in `main.py`.
- Added `--visual-algorithm` to choose which algorithm to visualize.
- Regenerated `results/comparison_table.csv` with A*, Dijkstra, RRT, and dynamic A* rows.
- Regenerated `results/path_length_graph.png` with RRT included.
- Regenerated `results/success_rate_graph.png` with RRT included.

### Verification
- Ran `.venv/bin/python main.py --no-visual` successfully.
- Verified RRT finds a valid path when one exists.
- Verified RRT paths start at the start position and end at the goal.
- Verified RRT paths do not cross obstacles.
- Verified RRT returns failure with an empty path when no path exists.
- Ran Python compile checks on the updated modules.
- Ran an automated RRT visualizer smoke test with a dummy video driver.
- Opened both regenerated result graphs and confirmed they render correctly.

### Notes
- This is a grid-adapted RRT, matching the frozen plan's implementation scope.
- RRT is sampling-based and not guaranteed to produce the shortest path.
- The current static scenario produced a successful RRT path of length `16`.

## Step 8: Documentation and demo

### Status
Not started. Step 8 is not done yet.

### What needs to be done
- Finish README.
- Finish technical writeup.
- Generate final result files.
- Record demo video.
- Add demo video link.

## Version 1 demo setup

### Status
Completed.

### What was done
- Added `--version1-demo` mode to `main.py`.
- Version 1 demo mode runs only A* and Dijkstra.
- Version 1 demo mode excludes RRT, dynamic obstacles, and replanning.
- Added separate Version 1 result files so the full comparison results are not overwritten:
  - `results/version1_comparison_table.csv`
  - `results/version1_path_length_graph.png`
  - `results/version1_success_rate_graph.png`
- Added a guard that switches visualization back to A* if `--version1-demo --visual-algorithm rrt` is requested.

### Verification
- Ran `.venv/bin/python main.py --version1-demo --no-visual` successfully.
- Verified the Version 1 CSV includes only A* and Dijkstra.
- Ran an automated Version 1 visual smoke test with a dummy video driver.
- Opened both Version 1 result graphs and confirmed they render correctly.

### Notes
- Step 8 is still not done because README writing, technical writeup, and recorded demo video are not completed yet.
- To run the Version 1 visual demo, use `.venv/bin/python main.py --version1-demo`.
- To run the Version 1 demo without opening Pygame, use `.venv/bin/python main.py --version1-demo --no-visual`.
