#!/usr/bin/env python3

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Int32
import random


class NumberPublisher(Node):
    """
    Publishes random integers at a fixed rate
    """
    
    def __init__(self):
        super().__init__('number_publisher')
        
        # Create publisher for Int32 messages
        self.publisher_ = self.create_publisher(Int32, 'number_topic', 10)
        
        # Timer to publish every 2 seconds
        self.timer = self.create_timer(2.0, self.timer_callback)
        
        # Counter to track message sequence
        self.counter = 0
        
        self.get_logger().info('Number Publisher started! Publishing random integers...')

    def timer_callback(self):
        """Publish a random integer"""
        msg = Int32()
        msg.data = random.randint(1, 100)  # Random number between 1-100
        self.publisher_.publish(msg)
        
        self.counter += 1
        self.get_logger().info(f'Publishing: {msg.data} (Message #{self.counter})')


def main(args=None):
    rclpy.init(args=args)
    node = NumberPublisher()
    
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()