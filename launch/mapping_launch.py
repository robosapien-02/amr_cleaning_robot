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
    nav2_params = os.path.join(pkg_share, 'config', 'nav2_params.yaml')

    # Get the share dir for explore/explore_lite
    # Change 'explore' below to 'explore_lite' if that's the real installed pkg name!
    explore_pkg_share = get_package_share_directory('explore_lite')
    explore_params = os.path.join(explore_pkg_share, 'config', 'params.yaml')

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
        ),
        Node(
            package='nav2_controller',
            executable='controller_server',
            output='screen',
            parameters=[nav2_params]
        ),
        Node(
            package='nav2_planner',
            executable='planner_server',
            output='screen',
            parameters=[nav2_params]
        ),
        Node(
            package='nav2_bt_navigator',
            executable='bt_navigator',
            output='screen',
            parameters=[nav2_params]
        ),
        Node(
            package='nav2_lifecycle_manager',
            executable='lifecycle_manager',
            name='lifecycle_manager_navigation',
            output='screen',
            parameters=[{'use_sim_time': False},
                        {'autostart': True},
                        {'node_names': [
                            'controller_server',
                            'planner_server',
                            'bt_navigator'
                        ]}]
        ),
        Node(
            package='explore_lite',    # or 'explore' if that's your pkg
            executable='explore',
            name='explore_node',
            parameters=[explore_params, {'use_sim_time': False}],
            output='screen'
            # No extra remappings needed if params.yaml is correct!
        ),
    ])
