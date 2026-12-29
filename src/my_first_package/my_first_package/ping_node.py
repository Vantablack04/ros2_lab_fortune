#!/usr/bin/env python3

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String
import time


class PingNode(Node):
    """
    Sends PING messages and receives PONG responses
    """
    
    def __init__(self):
        super().__init__('ping_node')
        
        # Publisher for PING messages
        self.ping_publisher = self.create_publisher(String, 'ping_topic', 10)
        
        # Subscriber for PONG responses
        self.pong_subscriber = self.create_subscription(
            String,
            'pong_topic',
            self.pong_callback,
            10
        )
        
        # Message counter and state
        self.ping_counter = 0
        self.waiting_for_pong = False
        self.last_ping_time = None
        
        # Start the ping-pong process after a short delay
        self.timer = self.create_timer(3.0, self.send_ping)
        
        self.get_logger().info('Ping Node started! Ready for communication...')

    def send_ping(self):
        """Send a PING message"""
        if self.waiting_for_pong:
            self.get_logger().warn('Still waiting for PONG, skipping PING...')
            return
            
        self.ping_counter += 1
        msg = String()
        msg.data = f'PING #{self.ping_counter}'
        
        self.ping_publisher.publish(msg)
        self.last_ping_time = time.time()
        self.waiting_for_pong = True
        
        self.get_logger().info(f'[ping_node]: Sent {msg.data}')

    def pong_callback(self, msg):
        """Handle incoming PONG messages"""
        if not self.waiting_for_pong:
            return
            
        # Calculate round-trip time
        round_trip_time = time.time() - self.last_ping_time
        
        # Extract PING number from PONG message
        try:
            ping_number = msg.data.split('#')[1]
            self.get_logger().info(
                f'[ping_node]: Received PONG for PING #{ping_number} '
                f'(Round-trip: {round_trip_time:.3f}s)'
            )
        except:
            self.get_logger().info(
                f'[ping_node]: Received {msg.data} '
                f'(Round-trip: {round_trip_time:.3f}s)'
            )
        
        self.waiting_for_pong = False
        
        # Send next PING after delay
        self.timer = self.create_timer(2.0, self.send_ping)


def main(args=None):
    rclpy.init(args=args)
    node = PingNode()
    
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()