# robo_description

ROS2 package containing the URDF/Xacro robot description, meshes, and launch files.

## Visualize in RViz
```bash
colcon build
source install/setup.bash
ros2 launch robo_description display.launch.py
```

Once RViz opens:
1. Click Add
2. Choose RobotModel
3. Set Description Topic to /robot_description

## Simulate in Gazebo
```bash
colcon build
source install/setup.bash
ros2 launch robo_description gazebo.launch.py
```

If simulation runs slowly, increase physics step size in Gazebo:
Physics → step size → change 0.001 to 0.01

## Package structure

- urdf/       robot description in Xacro format
- meshes/     STL mesh files for all robot links
- launch/     launch files for RViz and Gazebo

## Environment Setup

Add these to ~/.bashrc before launching:
```bash
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export GZ_SIM_SYSTEM_PLUGIN_PATH=/opt/ros/jazzy/lib
```
