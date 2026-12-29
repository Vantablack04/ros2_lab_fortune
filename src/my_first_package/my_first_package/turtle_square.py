#!/usr/bin/env python3

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math
import time


class TurtleSquare(Node):
    """
    Controls a turtle to draw a square
    """
    
    def __init__(self):
        super().__init__('turtle_square')
        
        # Create publisher for turtle commands
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        
        # Wait until turtlesim listens: DDS discovery can take a few seconds,
        # and commands published before that are simply lost
        deadline = time.monotonic() + 5.0
        while self.publisher_.get_subscription_count() == 0 and time.monotonic() < deadline:
            time.sleep(0.1)
        if self.publisher_.get_subscription_count() == 0:
            self.get_logger().warn('No subscriber on /turtle1/cmd_vel: is turtlesim running?')
        
        self.get_logger().info('Turtle Square controller started!')
        
        # Draw the square
        self.draw_square()

    def draw_square(self):
        """Draw a square by moving forward and turning 4 times"""
        side_time = 2.0                       # seconds moving forward at 2.0 m/s
        turn_speed = 1.0                      # rad/s
        turn_time = (math.pi / 2) / turn_speed  # exactly 90 degrees

        for i in range(4):
            if not rclpy.ok():
                return
            # Move forward
            self.get_logger().info(f'Moving forward (side {i+1}/4)')
            self.move_forward(side_time)

            # Turn 90 degrees
            self.get_logger().info(f'Turning 90 degrees (turn {i+1}/4)')
            self.turn(turn_time, turn_speed)

        self.get_logger().info('Square completed! 🎉')

    def drive(self, linear, angular, duration, rate_hz=50.0):
        """
        Publish the command continuously for `duration` seconds.

        turtlesim stops a turtle that has not received any command for one
        second: a single message followed by a long sleep would cut each
        side and each turn short, and the square would not close.
        """
        twist = Twist()
        twist.linear.x = linear
        twist.angular.z = angular
        end = time.monotonic() + duration
        while rclpy.ok() and time.monotonic() < end:
            self.publisher_.publish(twist)
            time.sleep(1.0 / rate_hz)

        # Stop, then pause briefly between actions
        self.stop_turtle()
        time.sleep(0.5)

    def move_forward(self, duration):
        """Move turtle forward for specified duration"""
        self.drive(2.0, 0.0, duration)

    def turn(self, duration, speed=1.0):
        """Turn turtle for specified duration"""
        self.drive(0.0, speed, duration)

    def stop_turtle(self):
        """Stop the turtle"""
        if rclpy.ok():
            self.publisher_.publish(Twist())


def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        # draw_square() runs synchronously in the constructor
        node = TurtleSquare()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if node is not None:
            node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()