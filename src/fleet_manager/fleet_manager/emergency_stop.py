#!/usr/bin/env python3
"""
Arrêt d'urgence de la flotte : diffuse un ordre « stop » prioritaire sur
/fleet_command, entendu par tous les robots quel que soit leur namespace.

Le nœud attend qu'au moins un robot soit abonné (2 s au plus) avant de publier,
puis laisse le temps au message de partir : publier juste après la création
du publisher fait souvent perdre le message, la découverte DDS n'étant pas finie.
"""
import time

import rclpy
from rclpy.node import Node
from fleet_interfaces.msg import FleetCommand


class EmergencyStop(Node):
    def __init__(self):
        super().__init__('emergency_stop')
        self.pub = self.create_publisher(FleetCommand, '/fleet_command', 10)

    def send(self, wait_s=2.0):
        deadline = time.monotonic() + wait_s
        while self.pub.get_subscription_count() == 0 and time.monotonic() < deadline:
            rclpy.spin_once(self, timeout_sec=0.1)

        listeners = self.pub.get_subscription_count()
        if listeners == 0:
            self.get_logger().warn('Aucun abonné sur /fleet_command : arrêt envoyé quand même')

        cmd = FleetCommand()
        cmd.command_id = 'EMERGENCY_STOP'
        cmd.timestamp = self.get_clock().now().to_msg()
        cmd.command_type = 'stop'
        cmd.priority = 10
        cmd.allow_interruption = False
        self.pub.publish(cmd)
        self.get_logger().info(f'🚨 EMERGENCY STOP SENT TO ALL ROBOTS ({listeners} abonné(s))')

        # laisse partir le message avant de quitter
        end = time.monotonic() + 0.5
        while time.monotonic() < end:
            rclpy.spin_once(self, timeout_sec=0.05)


def main():
    rclpy.init()
    node = EmergencyStop()
    try:
        node.send()
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
