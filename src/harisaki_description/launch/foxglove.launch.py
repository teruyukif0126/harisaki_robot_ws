from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def _create_robot_state_publisher(context):
    model_path = Path(LaunchConfiguration('model').perform(context))
    robot_description = model_path.read_text(encoding='utf-8')
    use_sim_time = ParameterValue(
        LaunchConfiguration('use_sim_time'),
        value_type=bool,
    )
    return [
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': robot_description,
                'use_sim_time': use_sim_time,
            }],
        )
    ]


def generate_launch_description():
    pkg_share = Path(get_package_share_directory('harisaki_description'))
    default_model = str(pkg_share / 'urdf' / 'harisaki_test_chassis.urdf')

    return LaunchDescription([
        DeclareLaunchArgument(
            'model',
            default_value=default_model,
            description='Absolute path to robot URDF file',
        ),
        DeclareLaunchArgument(
            'port',
            default_value='8765',
            description='WebSocket port for foxglove_bridge',
        ),
        DeclareLaunchArgument(
            'address',
            default_value='0.0.0.0',
            description='Bind address for foxglove_bridge',
        ),
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation (Gazebo) clock if true',
        ),
        OpaqueFunction(function=_create_robot_state_publisher),
        Node(
            package='foxglove_bridge',
            executable='foxglove_bridge',
            name='foxglove_bridge',
            output='screen',
            parameters=[{
                'port': ParameterValue(
                    LaunchConfiguration('port'),
                    value_type=int,
                ),
                'address': LaunchConfiguration('address'),
                'use_sim_time': ParameterValue(
                    LaunchConfiguration('use_sim_time'),
                    value_type=bool,
                ),
            }],
        ),
    ])
