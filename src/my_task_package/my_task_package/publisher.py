import rclpy
from std_msgs.msg import Int64
def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node("counter_publisher")
    publisher = node.create_publisher(Int64, 'counter', 10)
    msg = Int64()
    i = 0

###################################### 
    def timer_callback():
        nonlocal i
        msg.data = i
        i += 1
        node.get_logger().info('publishing: %d' % msg.data)
        publisher.publish(msg)

#######################################
    timer_= node.create_timer(0.3, timer_callback)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__' :
    main()    
