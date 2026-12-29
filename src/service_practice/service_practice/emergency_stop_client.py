#!/usr/bin/env python3
"""
Client d'arrêt d'urgence : simule une téléopération qui fait bouger la tortue
au hasard (10 Hz), puis déroule un scénario status -> stop -> status -> reset
-> status pour voir l'arrêt d'urgence prendre le dessus.
"""
import random
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from geometry_msgs.msg import Twist

from custom_interfaces.srv import EmergencyStop


class EmergencyStopClient(Node):
    def __init__(self):
        super().__init__('emergency_stop_client')
        self.cli = self.create_client(EmergencyStop, 'emergency_stop')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for the emergency_stop service...')

        # téléopération simulée : commandes aléatoires à 10 Hz
        self.cmd_vel_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.teleop_timer = self.create_timer(0.1, self.simulate_teleop)
        self.get_logger().info("Emergency Stop Client started. Commands: 'stop', 'reset', 'status'")

    def simulate_teleop(self):
        msg = Twist()
        msg.linear.x = random.uniform(0.5, 2.0)
        msg.angular.z = random.uniform(-1.0, 1.0)
        self.cmd_vel_pub.publish(msg)

    def send_command(self, command):
        request = EmergencyStop.Request()
        request.command = command
        future = self.cli.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        response = future.result()
        if response is None:
            self.get_logger().error(f'Service call failed: {future.exception()}')
            return False, ''
        self.get_logger().info(f'Emergency Stop Response: {response.message}')
        return response.success, response.message

    def spin_for(self, seconds):
        """Attend sans bloquer les callbacks (la téléopération continue)."""
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            rclpy.spin_once(self, timeout_sec=0.05)


def main():
    rclpy.init()
    node = EmergencyStopClient()
    try:
        node.spin_for(2.0)
        node.send_command('status')
        node.spin_for(1.0)
        node.send_command('stop')
        node.spin_for(3.0)
        node.send_command('status')
        node.spin_for(1.0)
        node.send_command('reset')
        node.spin_for(2.0)
        node.send_command('status')
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
