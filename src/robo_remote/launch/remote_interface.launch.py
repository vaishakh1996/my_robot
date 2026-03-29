import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.conditions import IfCondition
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    is_sim_arg = DeclareLaunchArgument(
        name='is_sim',
        default_value='true'
    )

    use_python_arg = DeclareLaunchArgument(
        name='use_python',
        default_value='true'
    )

    is_sim = LaunchConfiguration('is_sim')
    use_python = LaunchConfiguration('use_python')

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

    task_server_node_py = Node(
        package='robo_remote',
        executable='task_server.py',
        parameters=[
            moveit_config.to_dict(),
            {'use_sim_time': is_sim}
        ],
        condition=IfCondition(use_python)
    )

    return LaunchDescription([
        is_sim_arg,
        use_python_arg,
        task_server_node_py,
    ])
