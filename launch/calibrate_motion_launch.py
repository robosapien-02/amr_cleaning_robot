from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'mode',
            default_value='linear',
            description='Calibration mode: linear or angular'
        ),
        Node(
            package='homebot_0',
            executable='calibrate_motion',
            name='calibrate_motion',
            output='screen',
            parameters=[
                {
                    'mode': LaunchConfiguration('mode'),
                    'test_distance': 1.0,
                    'speed': 0.3,
                    'tolerance': 0.01,
                    'odom_linear_scale_correction': 1.0,
                    'test_angle': 360.0,
                    'odom_angular_scale_correction': 1.0,
                    'start_test': True,
                    'base_frame': 'base_link',
                    'odom_frame': 'odom',
                    'rate': 20
                }
            ]
        )
    ])
