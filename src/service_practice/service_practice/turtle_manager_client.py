#!/usr/bin/env python3
"""
Client du gestionnaire de tortues : fait apparaître deux tortues, tente un
doublon (refusé), liste, supprime, puis liste à nouveau.
"""
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from custom_interfaces.srv import TurtleManager


class TurtleManagerClient(Node):
    def __init__(self):
        super().__init__('turtle_manager_client')
        self.cli = self.create_client(TurtleManager, 'turtle_manager')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for the turtle_manager service...')

    def call(self, command, name='', x=0.0, y=0.0, theta=0.0):
        request = TurtleManager.Request()
        request.command, request.turtle_name = command, name
        request.x, request.y, request.theta = float(x), float(y), float(theta)
        future = self.cli.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        response = future.result()
        if response is None:
            self.get_logger().error(f'Service call failed: {future.exception()}')
        return response

    def spawn_turtle(self, name, x=5.0, y=5.0, theta=0.0):
        response = self.call('spawn', name, x, y, theta)
        if response:
            self.get_logger().info(f'Spawn Result: {response.message}')
        return bool(response and response.success)

    def list_turtles(self):
        response = self.call('list')
        if response:
            self.get_logger().info(f'List Result: {response.message}')
            if response.turtle_list:
                self.get_logger().info(f'Active turtles: {list(response.turtle_list)}')
            return list(response.turtle_list)
        return []

    def delete_turtle(self, name):
        response = self.call('delete', name)
        if response:
            self.get_logger().info(f'Delete Result: {response.message}')
        return bool(response and response.success)


def main():
    rclpy.init()
    client = TurtleManagerClient()
    try:
        client.spawn_turtle('turtle2', 2.0, 2.0, 1.57)
        time.sleep(1.0)
        client.spawn_turtle('turtle3', 8.0, 8.0, 3.14)
        time.sleep(1.0)
        client.spawn_turtle('turtle2', 1.0, 1.0, 0.0)  # doublon : doit échouer
        time.sleep(1.0)
        client.list_turtles()
        time.sleep(1.0)
        client.delete_turtle('turtle2')
        time.sleep(1.0)
        client.list_turtles()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        client.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
