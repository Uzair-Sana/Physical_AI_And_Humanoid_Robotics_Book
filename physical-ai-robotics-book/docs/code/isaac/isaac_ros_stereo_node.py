import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, PointCloud2
from cv_bridge import CvBridge
import cv2
import numpy as np

class IsaacROSStereoNode(Node):
    def __init__(self):
        super().__init__('isaac_ros_stereo_node')

        # Create publishers for dummy stereo images
        self.left_image_publisher = self.create_publisher(Image, 'left/image_raw', 10)
        self.right_image_publisher = self.create_publisher(Image, 'right/image_raw', 10)

        # Create subscribers for disparity and/or point cloud
        self.disparity_subscriber = self.create_subscription(
            Image,
            'disparity',
            self.disparity_callback,
            10
        )
        self.pointcloud_subscriber = self.create_subscription(
            PointCloud2,
            'point_cloud',
            self.pointcloud_callback,
            10
        )

        self.timer = self.create_timer(1.0, self.publish_stereo_images) # Publish every 1 second
        self.bridge = CvBridge()
        self.get_logger().info('Isaac ROS Stereo Node initialized.')

    def publish_stereo_images(self):
        # Create dummy images
        img_height, img_width = 480, 640
        left_img_np = np.zeros((img_height, img_width, 3), dtype=np.uint8)
        right_img_np = np.zeros((img_height, img_width, 3), dtype=np.uint8)

        # Add some simple visual cues (e.g., colored rectangles)
        cv2.rectangle(left_img_np, (50, 50), (150, 150), (255, 0, 0), -1) # Blue square on left
        cv2.rectangle(right_img_np, (100, 50), (200, 150), (0, 255, 0), -1) # Green square on right (shifted)

        # Convert numpy arrays to ROS Image messages
        left_msg = self.bridge.cv2_to_imgmsg(left_img_np, encoding='rgb8')
        right_msg = self.bridge.cv2_to_imgmsg(right_img_np, encoding='rgb8')

        # Set header timestamp
        current_time = self.get_clock().now().to_msg()
        left_msg.header.stamp = current_time
        left_msg.header.frame_id = 'left_camera_frame'
        right_msg.header.stamp = current_time
        right_msg.header.frame_id = 'right_camera_frame'

        self.left_image_publisher.publish(left_msg)
        self.right_image_publisher.publish(right_msg)
        self.get_logger().info('Published dummy stereo images.')

    def disparity_callback(self, msg):
        self.get_logger().info(f'Received disparity image: {msg.width}x{msg.height} pixels, encoding: {msg.encoding}')
        # You can process the disparity image here, e.g., convert to OpenCV format
        try:
            disparity_img = self.bridge.imgmsg_to_cv2(msg, desired_encoding='passthrough')
            # Example: print min/max disparity values
            if disparity_img.size > 0:
                self.get_logger().info(f'Disparity min: {np.min(disparity_img)}, max: {np.max(disparity_img)}')
        except Exception as e:
            self.get_logger().error(f'Could not convert disparity image: {e}')


    def pointcloud_callback(self, msg):
        self.get_logger().info(f'Received PointCloud2 with {msg.width * msg.height} points in frame {msg.header.frame_id}')
        # You can process the point cloud data here
        # For example, iterate through points or extract specific fields.
        # This is a conceptual node, so we'll just log its reception.

def main(args=None):
    rclpy.init(args=args)
    node = IsaacROSStereoNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
