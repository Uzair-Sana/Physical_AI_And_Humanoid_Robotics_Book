
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
import random

class GazeboRos2Interface(Node):

    def __init__(self):
        super().__init__('gazebo_ros2_interface')
        self.get_logger().info('Gazebo ROS 2 Interface Node has been started.')

        # Subscriber for /cmd_vel to control the robot
        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10)
        self.subscription  # prevent unused variable warning

        # Publisher for /scan (simulated LaserScan data)
        self.laser_scan_publisher = self.create_publisher(
            LaserScan,
            '/scan',
            10)
        self.timer = self.create_timer(1.0, self.publish_laser_scan) # Publish every 1 second

    def cmd_vel_callback(self, msg):
        self.get_logger().info(f'Received /cmd_vel - Linear X: {msg.linear.x}, Angular Z: {msg.angular.z}')
        # In a real scenario, this would interface with Gazebo's physics engine
        # For this example, we just log the received commands.
        pass

    def publish_laser_scan(self):
        scan_msg = LaserScan()
        scan_msg.header.stamp = self.get_clock().now().to_msg()
        scan_msg.header.frame_id = 'laser_frame'
        scan_msg.angle_min = -1.57 # -90 degrees
        scan_msg.angle_max = 1.57  # 90 degrees
        scan_msg.angle_increment = 0.01 # 0.01 radians per step
        scan_msg.time_increment = 0.0
        scan_msg.range_min = 0.1
        scan_msg.range_max = 10.0

        # Simulate some laser scan data
        num_readings = int((scan_msg.angle_max - scan_msg.angle_min) / scan_msg.angle_increment)
        scan_msg.ranges = [random.uniform(scan_msg.range_min, scan_msg.range_max) for _ in range(num_readings)]
        scan_msg.intensities = [] # Optional, can be left empty or filled with data

        self.laser_scan_publisher.publish(scan_msg)
        self.get_logger().info('Publishing simulated LaserScan data.')


def main(args=None):
    rclpy.init(args=args)
    node = GazeboRos2Interface()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
