#!/usr/bin/env python3

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Int32


class NumberSubscriber(Node):
    """
    Subscribes to numbers and doubles them
    """
    
    def __init__(self):
        super().__init__('number_subscriber')
        
        # Create subscriber
        self.subscription = self.create_subscription(
            Int32,
            'number_topic',
            self.listener_callback,
            10
        )
        
        # Counter for received messages
        self.received_count = 0
        
        self.get_logger().info('Number Subscriber started! Ready to double numbers...')

    def listener_callback(self, msg):
        """Double the received number and log it"""
        original_number = msg.data
        doubled_number = original_number * 2
        
        self.received_count += 1
        
        self.get_logger().info(
            f'Received: {original_number} | Doubled: {doubled_number} '
            f'(Total messages: {self.received_count})'
        )


def main(args=None):
    rclpy.init(args=args)
    node = NumberSubscriber()
    
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()