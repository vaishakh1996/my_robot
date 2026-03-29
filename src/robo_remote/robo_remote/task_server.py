#!/usr/bin/env python3
import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from moveit.planning import MoveItPy
from moveit.core.robot_state import RobotState
from robo_interfaces.action import RoboTask


class TaskServer(Node):

    def __init__(self):
        super().__init__('task_server')
        self.action_server = ActionServer(
            self,
            RoboTask,
            'task_server',
            self.goal_callback
        )
        self.myrobot = MoveItPy(node_name='moveit_py')
        self.myrobot_arm = self.myrobot.get_planning_component('arm_group')
        self.get_logger().info('Task server started')

    def goal_callback(self, goal_handle):
        self.get_logger().info(
            f'Received goal request with task number: {goal_handle.request.task_number}'
        )

        arm_state = RobotState(self.myrobot.get_robot_model())
        arm_joint_goal = []

        if goal_handle.request.task_number == 0:
            arm_joint_goal = np.array([0.0, 0.0, 0.0, 0.0, 0.0])
        elif goal_handle.request.task_number == 1:
            arm_joint_goal = np.array([-1.4, -0.6, -0.07, 0.0, 0.0])
        elif goal_handle.request.task_number == 2:
            arm_joint_goal = np.array([-1.57, 0.0, -0.9, 0.0, 0.0])
        else:
            self.get_logger().error('Invalid task number')
            result = RoboTask.Result()
            result.success = False
            goal_handle.abort()
            return result

        arm_state.set_joint_group_positions('arm_group', arm_joint_goal)
        self.myrobot_arm.set_start_state_to_current_state()
        self.myrobot_arm.set_goal_state(robot_state=arm_state)

        arm_plan_result = self.myrobot_arm.plan()

        if arm_plan_result:
            self.myrobot.execute(arm_plan_result.trajectory, controllers=[])
        else:
            self.get_logger().error('Planner failed')

        result = RoboTask.Result()
        result.success = True
        goal_handle.succeed()
        return result


def main():
    rclpy.init()
    task_server = TaskServer()
    rclpy.spin(task_server)
    task_server.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()