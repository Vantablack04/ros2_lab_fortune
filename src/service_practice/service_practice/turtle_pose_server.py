#!/usr/bin/env python3
"""Serveur « get_turtle_pose » : renvoie la dernière pose reçue sur /turtle1/pose."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from turtlesim.msg import Pose

from custom_interfaces.srv import TurtlePose


class TurtlePoseServer(Node):
    def __init__(self):
        super().__init__('turtle_pose_server')
        self.current_pose = None
        self.pose_sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.srv = self.create_service(TurtlePose, 'get_turtle_pose', self.handle_pose_request)
        self.get_logger().info('Turtle Pose Server started')

    def pose_callback(self, msg):
        self.current_pose = msg

    def handle_pose_request(self, request, response):
        if self.current_pose is None:
            self.get_logger().warn('No pose data received yet')
            return response  # x = y = theta = 0
        p = self.current_pose
        self.get_logger().info(f'Returning turtle pose: x={p.x:.2f}, y={p.y:.2f}, theta={p.theta:.2f}')
        response.x, response.y, response.theta = p.x, p.y, p.theta
        return response


def main():
    rclpy.init()
    node = TurtlePoseServer()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
