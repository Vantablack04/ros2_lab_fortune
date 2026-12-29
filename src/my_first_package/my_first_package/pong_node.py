#!/usr/bin/env python3

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class PongNode(Node):
    """
    Listens for PING messages and responds with PONG
    """
    
    def __init__(self):
        super().__init__('pong_node')
        
        # Subscriber for PING messages
        self.ping_subscriber = self.create_subscription(
            String,
            'ping_topic',
            self.ping_callback,
            10
        )
        
        # Publisher for PONG responses
        self.pong_publisher = self.create_publisher(String, 'pong_topic', 10)
        
        # Counter for tracking
        self.pong_counter = 0
        
        self.get_logger().info('Pong Node started! Waiting for PING messages...')

    def ping_callback(self, msg):
        """Handle incoming PING messages and respond with PONG"""
        self.pong_counter += 1
        
        # Extract PING number and create PONG response
        try:
            ping_number = msg.data.split('#')[1]
            pong_msg = f'PONG #{ping_number}'
        except:
            pong_msg = f'PONG #{self.pong_counter}'
        
        # Create and send PONG message
        response = String()
        response.data = pong_msg
        self.pong_publisher.publish(response)
        
        self.get_logger().info(
            f'[pong_node]: Received {msg.data}, sending {pong_msg}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = PongNode()
    
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()