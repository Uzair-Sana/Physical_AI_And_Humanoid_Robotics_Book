import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist

class VLAActionNode(Node):

    def __init__(self):
        super().__init__('vla_action_node')
        self.subscription = self.create_subscription(
            String,
            '/vla/action_plan',
            self.action_plan_callback,
            10
        )
        self.publisher_ = self.create_publisher(Twist, '/robot/joint_commands', 10)
        self.get_logger().info('VLA Action Node started. Waiting for action plan messages...')

    def action_plan_callback(self, msg):
        self.get_logger().info(f'Received action plan: "{msg.data}"')

        # Simulate translation to low-level robot commands
        self.get_logger().info('Translating high-level plan into low-level commands...')
        if "move red block to blue basket" in msg.data.lower():
            self.get_logger().info('Executing: grasp red block')
            self.get_logger().info('Executing: move to blue basket')
            self.get_logger().info('Executing: release block')

            # Publish a dummy Twist message for conceptual movement
            twist_msg = Twist()
            twist_msg.linear.x = 0.1 # Move forward
            twist_msg.angular.z = 0.0 # No rotation
            self.publisher_.publish(twist_msg)
            self.get_logger().info(f'Published dummy Twist command: linear.x={twist_msg.linear.x}')
        else:
            self.get_logger().info('Unknown action plan. No low-level commands executed.')

def main(args=None):
    rclpy.init(args=args)
    vla_action_node = VLAActionNode()
    rclpy.spin(vla_action_node)
    vla_action_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
