from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='homebot_0',
            executable='homebot',
            name='homebot',
            output='screen',
            parameters=[{
                'port_name': '/dev/ttyACM0',
                'linear_correction': 1.0,
                'angular_correction': 1.0,
                'publish_odom_transform': False,
                'use_sim_time': False
            }],
            remappings=[
                ('/odom', '/odom_raw')
            ]
        ),
        Node(
    package='tf2_ros',
    executable='static_transform_publisher',
    name='base_link_to_imu',
    arguments=[
        '--x', '0',
        '--y', '0',
        '--z', '0.07',
        '--qx', '0',
        '--qy', '0',
        '--qz', '0',
        '--qw', '1',
        '--frame-id', 'base_link',
        '--child-frame-id', 'base_imu_link'
    ],
    output='screen'
)


    ])
