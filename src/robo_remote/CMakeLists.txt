cmake_minimum_required(VERSION 3.8)
project(robo_remote)

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rclpy REQUIRED)
find_package(robo_interfaces REQUIRED)
find_package(moveit_ros_planning_interface REQUIRED)

ament_python_install_package(${PROJECT_NAME})

install(PROGRAMS
  robo_remote/task_server.py
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()