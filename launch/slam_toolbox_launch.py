from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_share = get_package_share_directory('homebot_0')
    homebot_launch = os.path.join(pkg_share, 'launch', 'homebot_launch.py')
    lidar_launch = os.path.join(pkg_share, 'launch', 'lidar_launch.py')
    slam_params = os.path.join(pkg_share, 'config', 'slam_toolbox_config.yaml')
    ekf_mapping = os.path.join(pkg_share, 'config', 'ekf_mapping.yaml')

    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(homebot_launch)
        ),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(lidar_launch)
        ),
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_filter_node',
            output='screen',
            parameters=[ekf_mapping, {'use_sim_time': False}],
            remappings=[
                ('/odometry/filtered', '/odom'),
                ('/imu', '/imu'),
                ('/odom_raw', '/odom_raw')
            ]
        ),
        Node(
            package='slam_toolbox',
            executable='sync_slam_toolbox_node',
            name='slam_toolbox',
            output='screen',
            parameters=[slam_params, {'use_sim_time': False}]
        )
    ])
