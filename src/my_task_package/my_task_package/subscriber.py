import rclpy
from std_msgs.msg import Int64
def main():
    rclpy.init()
    node = rclpy.create_node("counter_subscriber")

    def callback(msg):
        node.get_logger().info('I heard: %d' % msg.data)

    subscription = node.create_subscription(Int64, 'counter', callback, 10)
    
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()    