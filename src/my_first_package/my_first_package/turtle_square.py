#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time


class TurtleSquare(Node):
    """
    Controls a turtle to draw a square
    """
    
    def __init__(self):
        super().__init__('turtle_square')
        
        # Create publisher for turtle commands
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        
        # Wait for publisher to be ready
        time.sleep(1)
        
        self.get_logger().info('Turtle Square controller started!')
        
        # Draw the square
        self.draw_square()

    def draw_square(self):
        """Draw a square by moving forward and turning 4 times"""
        side_length = 2.0  # seconds moving forward
        turn_time = 1.8    # seconds for 90 degree turn
        
        for i in range(4):
            # Move forward
            self.get_logger().info(f'Moving forward (side {i+1}/4)')
            self.move_forward(side_length)
            
            # Turn 90 degrees
            self.get_logger().info(f'Turning 90 degrees (turn {i+1}/4)')
            self.turn(turn_time)
        
        self.get_logger().info('Square completed! 🎉')

    def move_forward(self, duration):
        """Move turtle forward for specified duration"""
        twist = Twist()
        twist.linear.x = 2.0  # Forward speed
        twist.angular.z = 0.0
        
        # Publish forward command
        self.publisher_.publish(twist)
        time.sleep(duration)
        
        # Stop
        self.stop_turtle()
        time.sleep(0.5)  # Brief pause between actions

    def turn(self, duration):
        """Turn turtle for specified duration"""
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 1.0  # Turn speed (rad/s)
        
        # Publish turn command
        self.publisher_.publish(twist)
        time.sleep(duration)
        
        # Stop
        self.stop_turtle()
        time.sleep(0.5)  # Brief pause between actions

    def stop_turtle(self):
        """Stop the turtle"""
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        self.publisher_.publish(twist)


def main(args=None):
    rclpy.init(args=args)
    node = TurtleSquare()
    
    # Since draw_square() runs synchronously, we can shutdown immediately after
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()