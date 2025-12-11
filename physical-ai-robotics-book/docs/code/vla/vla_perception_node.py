import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String

class VLAPerceptionNode(Node):

    def __init__(self):
        super().__init__('vla_perception_node')
        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )
        self.publisher_ = self.create_publisher(String, '/vla/perceived_objects', 10)
        self.get_logger().info('VLA Perception Node started. Waiting for image messages...')

    def image_callback(self, msg):
        self.get_logger().info('Received image message. Simulating object detection...')

        # In a real scenario, this would involve complex computer vision processing
        # For simulation, we just publish a dummy string.
        detected_objects = String()
        detected_objects.data = "Detected objects: red_block at (1.0, 0.5, 0.2), blue_basket at (0.8, -0.3, 0.1)"
        self.publisher_.publish(detected_objects)
        self.get_logger().info(f'Published: "{detected_objects.data}"')

def main(args=None):
    rclpy.init(args=args)
    vla_perception_node = VLAPerceptionNode()
    rclpy.spin(vla_perception_node)
    vla_perception_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
