#!/usr/bin/env python3
import random
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class LaserFilter(Node):
    def __init__(self):
        super().__init__('laser_filter')
        self.declare_parameter('start', True)
        self.declare_parameter('distance', 0.45)
        self.declare_parameter('Angle', 60)
        self.declare_parameter('linear', 0.8)
        self.declare_parameter('angular', 3.0)

        self.start = self.get_parameter('start').value
        self.Dist = self.get_parameter('distance').value
        self.Angle = self.get_parameter('Angle').value
        self.linear = self.get_parameter('linear').value
        self.angular = self.get_parameter('angular').value
        self.warning = [0, 0, 0]
        self.cmd = Twist()

        self.sub = self.create_subscription(LaserScan, "scan", self.callback, 10)
        self.cmd_pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.timer = self.create_timer(0.1, self.loop)

    def cancel(self):
        self.cmd_pub.publish(Twist())

    def callback(self, data):
        length = len(data.ranges)
        Index = int(self.Angle / 2 * length / 360)

        if (min(data.ranges[0:Index]) < self.Dist or min(data.ranges[(length - Index):]) < self.Dist):
            self.warning[1] = 1
        else:
            self.warning[1] = 0

        left_start = max(int(length/4)-Index, 0)
        left_end = min(int(length/4)+Index, length)
        if min(data.ranges[left_start:left_end]) < self.Dist:
            self.warning[0] = 1
        else:
            self.warning[0] = 0

        right_start = max(int(length*3/4)-Index, 0)
        right_end = min(int(length*3/4)+Index, length)
        if min(data.ranges[right_start:right_end]) < self.Dist:
            self.warning[2] = 1
        else:
            self.warning[2] = 0

    def loop(self):
        self.start = self.get_parameter('start').value
        self.Dist = self.get_parameter('distance').value
        self.Angle = self.get_parameter('Angle').value
        self.linear = self.get_parameter('linear').value
        self.angular = self.get_parameter('angular').value

        if self.start:
            if self.warning[1] == 0:
                self.cmd.linear.x = self.linear
                self.cmd.angular.z = 0.0
            elif self.warning[0] == 0:
                self.cmd.linear.x = 0.0
                self.cmd.angular.z = self.angular
            elif self.warning[2] == 0:
                self.cmd.linear.x = 0.0
                self.cmd.angular.z = -self.angular
            else:
                self.cmd.linear.x = 0.0
                self.cmd.angular.z = self.angular if random.randint(0,1) == 1 else -self.angular

            self.cmd_pub.publish(self.cmd)

def main(args=None):
    rclpy.init(args=args)
    node = LaserFilter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.cancel()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
