# my_robot — ROS2 Jazzy Robotic Arm

A ROS2 robotic arm project with Gazebo simulation, ros2_control, MoveIt motion planning, and a task server for programmatic robot control.

---

## Requirements

- ROS2 Jazzy
- Gazebo Harmonic
- CycloneDDS (`export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp` in `~/.bashrc`)

---

## Setup

```bash
cd ~/dev/my_robot
colcon build
source ~/.bashrc
```

---

## Launch Files

### 1. Gazebo Simulation
Spawns the robot in Gazebo with ros2_control and joint controllers active.
Always launch this first before anything else.

```bash
ros2 launch robo_description gazebo.launch.py
```

What it starts:
- Gazebo simulator with the robot URDF
- `joint_state_broadcaster` — publishes joint positions
- `arm_controller` — joint trajectory controller for the arm

Verify controllers are active:
```bash
ros2 control list_controllers
```

Expected output:
```
arm_controller          joint_trajectory_controller/JointTrajectoryController  active
joint_state_broadcaster joint_state_broadcaster/JointStateBroadcaster          active
```

---

### 2. MoveIt + RViz
Starts the MoveIt motion planning stack and RViz for interactive control.
Requires Gazebo to be running first.

```bash
ros2 launch robo_moveit moveit.launch.py
```

What it starts:
- `move_group` — MoveIt core, handles IK, planning, trajectory execution
- `rviz2` — with MoveIt motion planning plugin

How to use RViz:
1. Drag the interactive marker on the arm to set a goal pose
2. Click **Plan and Execute** to move the robot
3. Watch the robot move in Gazebo

Optional — launch without simulation (real robot):
```bash
ros2 launch robo_moveit moveit.launch.py is_sim:=false
```

---

### 3. MoveIt Python API
Runs a Python node that sends a pose goal to MoveIt programmatically — no RViz needed.
Requires Gazebo to be running first.

```bash
ros2 launch robo_examples simple_moveit_interface.launch.py
```

What it does:
- Rotates the base joint 90 degrees (1.57 rad)
- Plans the trajectory using OMPL
- Executes it through `arm_controller`

To change the goal position edit:
```
src/robo_examples/robo_examples/simple_moveit_interface.py
```

Modify the numpy array in `arm_state.set_joint_group_positions()`:
```python
np.array([1.57, 0.0, 0.0, 0.0, 0.0])
# [rotbase, shoulder_joint, elbow, wrist_pitch, wrist_roll]
# values in radians
```

---

### 4. Task Server
An action server that moves the robot to predefined positions based on a task ID.
Requires Gazebo to be running first.

```bash
ros2 launch robo_remote remote_interface.launch.py
```

Launch arguments:
```bash
# Real robot
ros2 launch robo_remote remote_interface.launch.py is_sim:=false

# Python implementation (default)
ros2 launch robo_remote remote_interface.launch.py use_python:=true
```

Send a task goal from a new terminal:
```bash
ros2 action send_goal /task_server robo_interfaces/action/RoboTask "{task_number: 0}"
ros2 action send_goal /task_server robo_interfaces/action/RoboTask "{task_number: 1}"
ros2 action send_goal /task_server robo_interfaces/action/RoboTask "{task_number: 2}"
```

Predefined tasks:

| Task ID | Name | Description |
|---|---|---|
| 0 | Home | All joints zero, gripper open |
| 1 | Pick | Arm moves to pick position, gripper closed |
| 2 | Rest | Arm bent on itself, gripper closed |

---

### 5. Real Robot Controllers (no simulation)
Launches ros2_control for the physical robot without Gazebo.

```bash
ros2 launch robo_controller controller.launch.py
```

---

## Full Stack — Typical Workflow

```
Terminal 1:  ros2 launch robo_description gazebo.launch.py
Terminal 2:  ros2 launch robo_moveit moveit.launch.py
             (use RViz to plan and execute manually)

             OR

Terminal 2:  ros2 launch robo_examples simple_moveit_interface.launch.py
             (move robot from code, one shot)

             OR

Terminal 2:  ros2 launch robo_remote remote_interface.launch.py
Terminal 3:  ros2 action send_goal /task_server robo_interfaces/action/RoboTask "{task_number: 1}"
             (task server — send any task on demand)
```

---

## Package Overview

| Package | Purpose |
|---|---|
| `robo_description` | URDF, meshes, Gazebo launch |
| `robo_moveit` | MoveIt config files, SRDF, launch file |
| `robo_controller` | ros2_control YAML, real robot launch |
| `robo_examples` | Example nodes (services, actions, MoveIt API) |
| `robo_interfaces` | Custom srv and action definitions |
| `robo_remote` | Task server, remote interface launch file |
| `robo_utils` | Utility nodes |

---

## Branches

| Branch | Contents |
|---|---|
| `master` | Stable — all working features |
| `feature/task-server` | Task server with MoveIt Python API |
| `feature/moveit-api` | MoveIt Python API node |
| `feature/services-lesson` | Service server/client, action server/client examples |
| `feature/camera_integration` | Camera integration work |
| `feature/gazebo_sim` | Gazebo simulation work |
