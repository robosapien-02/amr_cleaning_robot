from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_share = get_package_share_directory('homebot_0')
    lidar_launch = os.path.join(pkg_share, 'launch', 'lidar_launch.py')

    return LaunchDescription([
        Node(
            package='homebot_0',
            executable='homebot',
            name='homebot',
            output='screen',
            parameters=[os.path.join(pkg_share, 'config', 'ekf.yaml')],
            remappings=[('/odom', '/odom_raw')]
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(lidar_launch)
        ),
        Node(
            package='homebot_0',
            executable='laser_avoidance.py',
            name='laser_avoidance',
            output='screen'
        ),
    ])
