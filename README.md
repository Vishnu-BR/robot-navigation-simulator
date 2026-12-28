# Autonomous Robot Navigation Simulator

**Status — In progress**

The navigation algorithms and dynamic replanning demo are working. The [technical writeup](report/technical_writeup.md) still needs content, and the [demo video link](demos/demo_video_link.txt) is pending.

Watch a robot find a route through an 8 × 10 grid, then compare how much work three planners do to reach the same goal. A second scenario blocks the route after the robot takes three steps and asks A* to find a way around the new obstacle.

## How to run

Install the dependencies in a Python 3 environment and start the simulator.

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

The default window shows A*. Use `python3 main.py --visual-algorithm rrt` to watch RRT or substitute `dijkstra` for Dijkstra’s algorithm. Use `python3 main.py --no-visual` to regenerate the CSV and charts without opening a window.

## How the planners work

- **A\*** combines the distance already traveled with an estimate of the distance to the goal.
- **Dijkstra’s algorithm** visits cells in order of their lowest known travel cost.
- **Rapidly-exploring random tree (RRT)** grows a tree toward sampled positions until it reaches the goal.

The simulator uses **Python** for path planning and robot movement, **Pygame** for animation, **NumPy** for grid arrays, and **Matplotlib** for comparison charts.

## Results

In the [recorded run](results/comparison_table.csv) with seed 7, all three planners found a 16-step route through the same 12 static obstacles. They explored different numbers of nodes.

| Planner | Path length | Nodes explored | Collisions |
| --- | ---: | ---: | ---: |
| A* | 16 | 56 | 0 |
| Dijkstra | 16 | 68 | 0 |
| RRT | 16 | 33 | 0 |

When an obstacle blocked the planned route, A* replanned once and reached the goal in 18 steps with zero collisions. These counts describe one map. Changing the obstacle layout can change which planner explores the fewest nodes.
