#!/usr/bin/env python3
"""Client « add_two_ints » : enchaîne des cas de test et affiche chaque réponse."""
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from custom_interfaces.srv import AddTwoInts


class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__('add_two_ints_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for the add_two_ints service...')

    def call(self, a, b):
        request = AddTwoInts.Request()
        request.a, request.b = a, b
        future = self.cli.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is None:
            self.get_logger().error(f'Service call failed: {future.exception()}')
            return None, None
        return future.result().sum, future.result().message


def main():
    rclpy.init()
    node = AddTwoIntsClient()
    test_cases = [
        (5, 3),
        (10, 0),     # « division par zéro »
        (0, 0),      # les deux à zéro
        (150, 200),  # multiplication
        (2, 8),      # soustraction
    ]
    try:
        for a, b in test_cases:
            node.get_logger().info(f'Requesting {a} + {b}')
            result, message = node.call(a, b)
            node.get_logger().info(f'Result: {result}, Message: {message}')
            time.sleep(1.0)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
