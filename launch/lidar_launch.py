from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rplidar_ros',
            executable='rplidar_node',
            name='rplidar_node',
            output='screen',
            parameters=[{
                'serial_port': '/dev/ttyACM1',
                'frame_id': 'laser_frame',
                'serial_baudrate': 115200,
                'inverted': False,
                'angle_compensate': True
            }]
        ),

        Node(
    package='tf2_ros',
    executable='static_transform_publisher',
    name='base_footprint_to_laser',
    arguments=[
        '--x', '0',
        '--y', '0',
        '--z', '0.15',
        '--qx', '0',
        '--qy', '0',
        '--qz', '1',
        '--qw', '0',
        '--frame-id', 'base_link',
        '--child-frame-id', 'laser_frame'
    ],
    output='screen'
)


    ])
