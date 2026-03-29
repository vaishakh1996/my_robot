import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    is_sim_arg = DeclareLaunchArgument(
        name='is_sim',
        default_value='true',
        description='Use simulation or real robot'
    )

    is_sim = LaunchConfiguration('is_sim')

    moveit_config = (
        MoveItConfigsBuilder(
            robot_name='myrobot',
            package_name='robo_moveit'
        )
        .robot_description(
            file_path=os.path.join(
                get_package_share_directory('robo_description'),
                'urdf',
                'myrobot.urdf.xacro'
            )
        )
        .robot_description_semantic(
            file_path=os.path.join(
                get_package_share_directory('robo_moveit'),
                'config',
                'robo_moveit.srdf'
            )
        )
        .trajectory_execution(
            file_path=os.path.join(
                get_package_share_directory('robo_moveit'),
                'config',
                'moveit_controllers.yaml'
            )
        )
        .planning_pipelines(
            pipelines=['ompl']
        )
        .to_moveit_configs()
    )

    move_group_node = Node(
        package='moveit_ros_move_group',
        executable='move_group',
        output='screen',
        parameters=[
            moveit_config.to_dict(),
            {'use_sim_time': is_sim},
            {'publish_robot_description_semantic': True}
        ],
        arguments=['--ros-args', '--log-level', 'info']
    )

    rviz_config = os.path.join(
        get_package_share_directory('robo_moveit'),
        'config',
        'moveit.rviz'
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config],
        parameters=[
            moveit_config.robot_description,
            moveit_config.robot_description_semantic,
            moveit_config.robot_description_kinematics,
            moveit_config.joint_limits,
        ]
    )

    return LaunchDescription([
        is_sim_arg,
        move_group_node,
        rviz_node,
    ])