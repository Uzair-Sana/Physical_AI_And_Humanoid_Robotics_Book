
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np

class UnityRobotController(Node):

    def __init__(self):
        super().__init__('unity_robot_controller')
        self.get_logger().info('Unity Robot Controller Node has been started.')

        # Publisher for /unity_cmd_vel to control the Unity robot
        self.cmd_vel_publisher = self.create_publisher(
            Twist,
            '/unity_cmd_vel',
            10)
        self.timer = self.create_timer(0.5, self.publish_cmd_vel) # Publish every 0.5 seconds

        # Subscriber for /unity_camer-image
        self.image_subscription = self.create_subscription(
            Image,
            '/unity_camer-image',
            self.image_callback,
            10)
        self.image_subscription # prevent unused variable warning

        self.bridge = CvBridge()
        self.linear_speed = 0.5
        self.angular_speed = 0.0

    def publish_cmd_vel(self):
        twist_msg = Twist()
        twist_msg.linear.x = self.linear_speed
        twist_msg.angular.z = self.angular_speed
        self.cmd_vel_publisher.publish(twist_msg)
        self.get_logger().info(f'Publishing /unity_cmd_vel - Linear X: {self.linear_speed}, Angular Z: {self.angular_speed}')

    def image_callback(self, msg):
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            # Process the image, e.g., display it or perform object detection
            # For this example, we'll just log its shape and then display it
            self.get_logger().info(f'Received image with shape: {cv_image.shape}')

            # Display the image (optional, requires a display server)
            # cv2.imshow("Unity Camera Image", cv_image)
            # cv2.waitKey(1) # Refresh every 1ms

        except Exception as e:
            self.get_logger().error(f'Error converting image: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = UnityRobotController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
    # cv2.destroyAllWindows() # Close any OpenCV windows

if __name__ == '__main__':
    main()
