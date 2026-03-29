import os
from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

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
        .moveit_cpp(
            file_path=os.path.join(
                get_package_share_directory('robo_moveit'),
                'config',
                'planning_python_api.yaml'
            )
        )
        .to_moveit_configs()
    )

    simple_moveit_interface_node = Node(
        package='robo_examples',
        executable='simple_moveit_interface',
        parameters=[
            moveit_config.to_dict(),
            {'use_sim_time': True}
        ]
    )

    return LaunchDescription([
        simple_moveit_interface_node,
    ])
