# Autonomous Robot Navigation Simulator - Detailed Project Plan

## 1. Project Overview

### Project title
Autonomous Robot Navigation Simulator

### Theme
From game-playing AI agents to robots that can perceive, plan, and act.

### Main goal
Build a simulated robot that can move from a start position to a target position while avoiding obstacles. The robot should understand its grid environment, plan a path, move safely, detect blocked paths, replan when the environment changes, and compare different navigation algorithms visually.

### Portfolio goal
This should be the main project in the college portfolio. The finished version should clearly show algorithmic thinking, robotics concepts, visualization, experimentation, and results.

### Recommended final target
Version 2 is the recommended portfolio version. Version 1 is the minimum complete version. Version 3 is optional and should only be added after Version 2 is stable and well documented.

---

## 2. Project Versions

### Version 1: Minimum Good Version

#### Purpose
Create a complete, working simulator that demonstrates path planning and obstacle avoidance using classical algorithms.

#### Tools
- Python
- Pygame for visualization
- NumPy for grid representation and numerical operations
- Matplotlib for result graphs
- GitHub for version control and portfolio presentation
- Demo video for final showcase

#### Core features
- 2D grid world
- Robot start position
- Goal position
- Static obstacles
- A* path planning
- Dijkstra path planning
- Robot movement along planned path
- Collision detection
- Path length comparison
- Runtime comparison
- Nodes explored comparison

#### Demo message
The Version 1 demo should communicate:

"The robot starts here, plans a path, avoids obstacles, reaches the goal, and I compare A* vs Dijkstra."

#### Version 1 acceptance criteria
- The simulator window opens successfully.
- The grid is visible.
- Start, goal, obstacles, robot, explored nodes, and final path are visually distinct.
- A* produces a valid path when a path exists.
- Dijkstra produces a valid path when a path exists.
- The robot follows the selected path without entering obstacle cells.
- The app reports path length, runtime, and explored nodes.
- The app handles no-path cases without crashing.

---

### Version 2: Strong Scholarship / Portfolio Version

#### Purpose
Make the project feel more robotics-like by adding dynamic obstacles, replanning, RRT, and richer metrics.

#### New features
- Dynamic obstacles that appear or move after the robot starts.
- Blocked-path detection.
- Robot stopping or slowing when the current path becomes invalid.
- Automatic replanning from the robot's current position.
- RRT algorithm for robotics-style planning.
- More complete metrics.
- Scenario presets.
- Comparison results saved to files.

#### Algorithms to compare
- Dijkstra: finds shortest paths but can explore many nodes.
- A*: uses a heuristic to usually find shortest paths faster.
- RRT: useful for robotics-style exploration and sampling-based planning.

#### Metrics to track
- Path length
- Runtime
- Number of nodes explored
- Number of collisions or blocked movement attempts
- Success or failure
- Success rate across multiple runs
- Replanning count

#### Version 2 acceptance criteria
- A dynamic obstacle can block the robot's active path.
- The robot detects that the path is blocked.
- The robot does not continue blindly into the obstacle.
- The robot replans from its current position.
- The robot continues toward the goal if a new path exists.
- A*, Dijkstra, and RRT can be compared on the same scenario.
- Results can be saved to CSV.
- At least two graphs can be generated from the results.

---

### Version 3: Excellent Optional Version

#### Purpose
Add a reinforcement learning agent after the classical navigation simulator is working well.

#### RL agent behavior
The agent learns to:
- Move up
- Move down
- Move left
- Move right
- Avoid obstacles
- Reach the goal

#### Reward design
- Positive reward for reaching the goal.
- Small positive reward for moving closer to the goal.
- Negative reward for collisions.
- Negative reward for invalid moves.
- Small negative reward per step to encourage shorter paths.

#### RL metrics
- Episode reward
- Episode length
- Success rate
- Collision count
- Training progress over time

#### Version 3 acceptance criteria
- The RL agent can train across many episodes.
- Training progress can be plotted.
- The learned policy can be visualized in the simulator.
- RL results can be compared against A*, Dijkstra, and RRT.

---

## 3. Final Repository Structure

The GitHub repository should look like this:

```text
autonomous-robot-navigation/
├── README.md
├── requirements.txt
├── main.py
├── simulator/
│   ├── grid_world.py
│   ├── robot.py
│   ├── obstacles.py
│   └── visualizer.py
├── algorithms/
│   ├── astar.py
│   ├── dijkstra.py
│   ├── rrt.py
│   └── rl_agent.py
├── results/
│   ├── comparison_table.csv
│   ├── path_length_graph.png
│   └── success_rate_graph.png
├── demos/
│   └── demo_video_link.txt
└── report/
    └── technical_writeup.md
```

Note: files inside `results/` are generated after experiments run. During the initial scaffold, the folder can contain placeholder files or be created when the first results are saved.

---

## 4. File Responsibilities

### Root files

#### README.md
The main portfolio-facing explanation of the project. It should explain why the project was built, what problem it solves, how the simulator works, what algorithms were used, what results were observed, and how to run the project.

#### requirements.txt
List all Python dependencies required to run the project.

Expected dependencies:
- pygame
- numpy
- matplotlib

Optional tools:
- pandas, only if using dataframe-based result analysis.
- tqdm, only if adding RL training progress bars in Version 3.

#### main.py
The main entry point for the simulator.

Responsibilities:
- Initialize the simulator.
- Create the grid world.
- Create the robot.
- Select the algorithm.
- Start, pause, reset, and run the simulation.
- Collect metrics.
- Save results when needed.
- Connect the environment, algorithms, robot, and visualizer.

---

### simulator/grid_world.py

#### Purpose
Represent the robot's environment.

#### Responsibilities
- Store grid width and height.
- Store start position.
- Store goal position.
- Store obstacle positions.
- Check if a cell is inside the grid.
- Check if a cell is walkable.
- Return valid neighboring cells.
- Add obstacles.
- Remove obstacles.
- Reset the grid.
- Support static and dynamic obstacle updates.

#### Important concepts
- The grid is a 2D environment.
- Each cell can be empty, blocked, start, goal, or occupied by the robot.
- The robot should only move to valid, non-obstacle cells.

---

### simulator/robot.py

#### Purpose
Represent the robot and its movement through the environment.

#### Responsibilities
- Store the robot's current position.
- Store the robot's active path.
- Move one step at a time.
- Detect when the next step is blocked.
- Count collisions or blocked movement attempts.
- Trigger replanning when needed.
- Track whether the robot has reached the goal.

#### Robot states
- idle
- planning
- moving
- blocked
- replanning
- reached_goal
- failed

---

### simulator/obstacles.py

#### Purpose
Generate and update obstacles.

#### Responsibilities
- Generate random static obstacles.
- Generate obstacle layouts for preset scenarios.
- Add dynamic obstacles during a simulation.
- Move selected obstacles during a simulation.
- Avoid placing obstacles on the start or goal.
- Avoid placing obstacles directly on the robot.

#### Version 1 behavior
Only static obstacles are required.

#### Version 2 behavior
Dynamic obstacles should appear or move after the robot starts. If a dynamic obstacle blocks the robot's active path, the robot must replan.

---

### simulator/visualizer.py

#### Purpose
Draw the simulator using Pygame.

#### Responsibilities
- Draw the grid.
- Draw obstacles.
- Draw the start cell.
- Draw the goal cell.
- Draw the robot.
- Draw explored nodes.
- Draw the final path.
- Draw dynamic obstacles.
- Draw metrics.
- Draw current algorithm name.
- Draw simulation status.

#### Suggested visual colors
- Empty cell: white or light gray
- Obstacle: dark gray or black
- Start: green
- Goal: red
- Robot: blue
- Explored nodes: light blue
- Final path: yellow
- Dynamic obstacle: purple or orange

---

### algorithms/astar.py

#### Purpose
Implement A* search.

#### Inputs
- Grid world
- Start position
- Goal position

#### Outputs
- Final path
- Explored nodes
- Runtime
- Success or failure

#### Heuristic
Use Manhattan distance for grid movement:

```text
abs(current_x - goal_x) + abs(current_y - goal_y)
```

#### Expected behavior
A* should usually explore fewer nodes than Dijkstra because it uses a heuristic to guide the search toward the goal.

---

### algorithms/dijkstra.py

#### Purpose
Implement Dijkstra's algorithm.

#### Inputs
- Grid world
- Start position
- Goal position

#### Outputs
- Final path
- Explored nodes
- Runtime
- Success or failure

#### Expected behavior
Dijkstra should find the shortest path, but it may explore more nodes than A* because it does not use a heuristic.

---

### algorithms/rrt.py

#### Purpose
Implement Rapidly-exploring Random Tree for Version 2.

#### Scope for this project
Use a grid-adapted RRT in Version 2 so it works with the same simulator, obstacles, metrics, and visualization as A* and Dijkstra. A continuous-space RRT can be listed as future work.

#### Inputs
- Grid world
- Start position
- Goal position
- Obstacle information

#### Outputs
- Planned path
- Tree nodes
- Runtime
- Success or failure

#### Expected behavior
RRT should demonstrate a robotics-style planning method. It may not always find the shortest path, but it is useful for showing sampling-based planning.

---

### algorithms/rl_agent.py

#### Purpose
Implement the optional reinforcement learning agent for Version 3.

#### Responsibilities
- Define actions.
- Define rewards.
- Train over multiple episodes.
- Track training metrics.
- Save learned behavior or policy.
- Evaluate the trained agent.

#### Actions
- Up
- Down
- Left
- Right

#### Rewards
- Goal reached: large positive reward.
- Collision: negative reward.
- Invalid move: negative reward.
- Step taken: small negative reward.
- Move closer to goal: small positive reward.

---

## 5. README Structure

Use this exact section order:

```markdown
# Autonomous Robot Navigation Simulator

## Why I built this
## Problem statement
## Features
## Algorithms used
## How the simulator works
## Results
## Algorithm comparison
## Demo video
## What I learned
## Limitations
## Future improvements
## How to run
```

### What each README section should contain

#### Why I built this
Explain that the project connects AI search algorithms with robotics navigation. Mention that the goal is to move beyond simple game-playing AI and build a simulator where an agent can perceive, plan, act, and adapt.

#### Problem statement
Explain the navigation problem: a robot must move from a start position to a goal while avoiding obstacles. In the stronger version, the environment can change, so the robot must replan.

#### Features
List the major simulator features:
- 2D grid world
- Start and goal positions
- Static obstacles
- Dynamic obstacles
- A* planning
- Dijkstra planning
- RRT planning
- Robot animation
- Collision detection
- Replanning
- Metrics and comparison graphs

#### Algorithms used
Explain each algorithm in simple but technical language:
- Dijkstra searches by lowest cost from the start.
- A* improves Dijkstra by using a heuristic.
- RRT grows a random exploration tree, which is common in robotics planning.
- RL agent is optional and learns by trial and error.

#### How the simulator works
Explain the flow:
- Create the grid.
- Place start, goal, and obstacles.
- Select an algorithm.
- Plan a path.
- Animate the robot.
- Detect obstacles.
- Replan if the path becomes blocked.
- Record metrics.

#### Results
Include screenshots, result summaries, or generated graphs.

#### Algorithm comparison
Compare A*, Dijkstra, and RRT using path length, runtime, explored nodes, replanning count, and success rate.

#### Demo video
Add a link to the recorded demo video.

#### What I learned
Discuss path planning, heuristics, search algorithms, robotics simulation, replanning, metrics, and visualization.

#### Limitations
Mention that the simulator uses a simplified grid world and does not model real-world robot physics, noisy sensors, wheel motion, or hardware constraints.

#### Future improvements
Mention possible improvements:
- Better dynamic obstacle behavior
- Real sensor simulation
- D* Lite
- SLAM concepts
- Continuous-space planning
- Better RL training
- 3D visualization

#### How to run
Include setup commands:

```bash
pip install -r requirements.txt
python main.py
```

---

## 6. Simulator Flow

### Normal planning flow
1. Start the program.
2. Create the grid.
3. Place the start position.
4. Place the goal position.
5. Place obstacles.
6. Select an algorithm.
7. Run the planner.
8. Store the path and explored nodes.
9. Animate the robot along the path.
10. Stop when the robot reaches the goal.
11. Show final metrics.

### Dynamic replanning flow
1. Robot starts moving along the current path.
2. A dynamic obstacle appears or moves.
3. Simulator checks whether the current path is blocked.
4. If not blocked, robot continues.
5. If blocked, robot stops.
6. Planner runs again from the robot's current position.
7. Robot follows the new path.
8. Replanning count increases.
9. Simulation ends when the robot reaches the goal or no path exists.

---

## 7. Metrics Plan

### Required metrics
- Algorithm name
- Path length
- Runtime in milliseconds
- Nodes explored
- Collision count
- Replanning count
- Success or failure

### Version 2 batch metrics
For repeated experiments, track:
- Number of trials
- Number of successful trials
- Success rate
- Average path length
- Average runtime
- Average nodes explored
- Average replanning count

### CSV output
`results/comparison_table.csv` should include columns like:

```text
algorithm,scenario,path_length,runtime_ms,nodes_explored,collisions,replans,success
```

---

## 8. Graph Plan

### path_length_graph.png
Compare path length across algorithms.

### success_rate_graph.png
Compare success rate across algorithms and scenarios.

### Optional extra graphs
- Runtime comparison
- Nodes explored comparison
- Replanning count comparison
- RL reward curve

---

## 9. Demo Video Plan

### Demo length
Aim for 2 to 4 minutes.

### Demo script
1. Show the project title.
2. Explain the grid world.
3. Point out the robot start and goal.
4. Show obstacles.
5. Run A*.
6. Show the robot following the path.
7. Run Dijkstra.
8. Compare path length, runtime, and explored nodes.
9. Show a dynamic obstacle blocking the path.
10. Show the robot replanning.
11. Show final results and graphs.

### Demo video link
Store the final video link in:

```text
demos/demo_video_link.txt
```

---

## 10. Technical Writeup Plan

The report should be more detailed than the README.

### Suggested report sections
- Abstract
- Introduction
- Problem statement
- System design
- Grid world representation
- Robot model
- Obstacle model
- A* algorithm
- Dijkstra algorithm
- RRT algorithm
- Dynamic replanning
- Metrics
- Experiments
- Results
- Limitations
- Future work
- Conclusion

---

## 11. Implementation Milestones

### Milestone 1: Project scaffold
- Create folders.
- Create empty Python files.
- Create README.
- Create requirements.txt.
- Create initial technical writeup.

### Milestone 2: Static grid world
- Implement grid creation.
- Add start and goal.
- Add static obstacles.
- Add valid movement checks.
- Add collision checks.

### Milestone 3: A* and Dijkstra
- Implement A*.
- Implement Dijkstra.
- Return path, explored nodes, runtime, and success status.
- Verify paths do not cross obstacles.

### Milestone 4: Pygame visualization
- Draw the grid.
- Draw start, goal, robot, and obstacles.
- Draw explored nodes.
- Draw final path.
- Animate robot movement.

### Milestone 5: Metrics and comparison
- Track runtime.
- Track path length.
- Track explored nodes.
- Track success or failure.
- Save comparison table.
- Generate graphs.

### Milestone 6: Dynamic obstacles and replanning
- Add dynamic obstacle behavior.
- Detect blocked active paths.
- Stop robot when path is blocked.
- Replan from current position.
- Track replanning count.

### Milestone 7: RRT
- Implement RRT.
- Visualize RRT exploration.
- Compare RRT against A* and Dijkstra.

### Milestone 8: Documentation and demo
- Finish README.
- Finish technical writeup.
- Generate final result files.
- Record demo video.
- Add demo video link.

### Milestone 9: Optional RL extension
- Add RL environment wrapper.
- Implement basic Q-learning.
- Train the agent.
- Plot training results.
- Compare against classical algorithms.

---

## 12. Testing Checklist

### Grid tests
- Empty grid has correct dimensions.
- Obstacles are stored correctly.
- Start and goal are never obstacles.
- Invalid coordinates are rejected.
- Neighbor generation only returns valid cells.

### Algorithm tests
- A* finds a path on an open grid.
- Dijkstra finds a path on an open grid.
- A* and Dijkstra avoid obstacles.
- A* and Dijkstra return failure when no path exists.
- A* and Dijkstra produce valid paths from start to goal.

### Robot tests
- Robot starts at the start position.
- Robot moves one cell at a time.
- Robot does not move into obstacles.
- Robot detects blocked next steps.
- Robot reaches the goal when a valid path exists.

### Replanning tests
- Dynamic obstacle appears on active path.
- Robot detects the blocked path.
- Robot replans from current position.
- Replanning count increases.
- Robot reports failure if no new path exists.

### Results tests
- Metrics are recorded after each run.
- CSV file is generated.
- Graph files are generated.
- Metrics reset between simulations.

---

## 13. Final Portfolio Checklist

- GitHub repository has clean folder structure.
- README is complete and easy to understand.
- Project can run with `python main.py`.
- Demo video is linked.
- Results files are included.
- Technical writeup is included.
- Code is separated into simulator and algorithms.
- A* and Dijkstra work correctly.
- Dynamic replanning works for Version 2.
- RRT is included for Version 2.
- RL agent is clearly marked optional if not complete.

---

## 14. Recommended Build Order

Build in this order:

1. Project folders and README.
2. Static grid world.
3. A*.
4. Dijkstra.
5. Pygame visualization.
6. Robot animation.
7. Metrics.
8. CSV and graphs.
9. Dynamic obstacles.
10. Replanning.
11. RRT.
12. Documentation.
13. Demo video.
14. Optional RL.

Do not start Version 3 until Version 2 has a strong demo.
