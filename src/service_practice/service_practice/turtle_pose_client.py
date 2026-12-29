#!/usr/bin/env python3
"""Client « get_turtle_pose » : interroge le serveur toutes les 2 secondes."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from custom_interfaces.srv import TurtlePose


class TurtlePoseClient(Node):
    def __init__(self):
        super().__init__('turtle_pose_client')
        self.cli = self.create_client(TurtlePose, 'get_turtle_pose')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for the get_turtle_pose service...')
        self.pending = None
        self.timer = self.create_timer(2.0, self.request_pose)

    def request_pose(self):
        if self.pending is not None and not self.pending.done():
            return  # la requête précédente n'a pas encore répondu
        self.pending = self.cli.call_async(TurtlePose.Request())
        self.pending.add_done_callback(self.show_pose)

    def show_pose(self, future):
        r = future.result()
        if r is None:
            self.get_logger().error(f'Service call failed: {future.exception()}')
            return
        self.get_logger().info(f'Current Turtle Pose: X {r.x:.2f} | Y {r.y:.2f} | Theta {r.theta:.2f} rad')


def main():
    rclpy.init()
    node = TurtlePoseClient()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
