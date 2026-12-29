#!/usr/bin/env python3

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class SimpleSubscriber(Node):
    """
    A simple subscriber node that receives messages and counts them.
    """
    
    def __init__(self):
        # Initialize the node with name 'simple_subscriber'
        super().__init__('simple_subscriber')
        
        # Create a subscriber
        # Parameters: message_type, topic_name, callback_function, queue_size
        self.subscription = self.create_subscription(
            String,
            'my_topic',
            self.listener_callback,
            10)
        
        # Add counter variable in __init__() - TASK 1
        self.message_count = 0
        
        # Log startup message
        self.get_logger().info('Subscriber node started! Waiting for messages...')

    def listener_callback(self, msg):
        """
        This function is called every time a message is received.
        """
        # Log the received message
        self.get_logger().info(f'I heard: "{msg.data}"')
        
        # Increment counter in listener_callback() - TASK 2
        self.message_count += 1
        
        # Print total count - TASK 3
        self.get_logger().info(f'Total messages received: {self.message_count}')


def main(args=None):
    # Initialize ROS2 Python client library
    rclpy.init(args=args)
    
    # Create our node
    node = SimpleSubscriber()
    
    # Keep the node running (and processing messages)
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()