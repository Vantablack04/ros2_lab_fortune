#!/usr/bin/env python3
"""
Serveur d'arrêt d'urgence pour turtlesim.

Service « emergency_stop » : "stop" fige la tortue, "reset" rend la main,
"status" indique l'état. Tant que l'arrêt est actif, une vitesse nulle est
republiée toutes les 100 ms : elle écrase les ordres d'une téléopération.
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from geometry_msgs.msg import Twist

from custom_interfaces.srv import EmergencyStop


class EmergencyStopServer(Node):
    def __init__(self):
        super().__init__('emergency_stop_server')
        self.emergency_stop_active = False
        self.cmd_vel_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.srv = self.create_service(EmergencyStop, 'emergency_stop', self.handle_emergency_stop)
        self.safety_timer = self.create_timer(0.1, self.safety_callback)
        self.get_logger().info('Emergency Stop System is ready')

    def handle_emergency_stop(self, request, response):
        if request.command == 'stop':
            if not self.emergency_stop_active:
                self.emergency_stop_active = True
                self.publish_zero_velocity()
                response.success = True
                response.message = 'EMERGENCY STOP ACTIVATED - All movement stopped'
                self.get_logger().warn(response.message)
            else:
                response.success = True
                response.message = 'Emergency stop already active'

        elif request.command == 'reset':
            if self.emergency_stop_active:
                self.emergency_stop_active = False
                response.success = True
                response.message = 'Emergency stop reset - Normal operation resumed'
                self.get_logger().info(response.message)
            else:
                response.success = True
                response.message = 'No active emergency stop to reset'

        elif request.command == 'status':
            status = 'ACTIVE' if self.emergency_stop_active else 'INACTIVE'
            response.success = True
            response.message = f'Emergency stop status: {status}'

        else:
            response.success = False
            response.message = f"Unknown command: {request.command}. Use 'stop', 'reset', or 'status'"

        return response

    def publish_zero_velocity(self):
        self.cmd_vel_pub.publish(Twist())

    def safety_callback(self):
        """Tant que l'arrêt est actif, on maintient une vitesse nulle."""
        if self.emergency_stop_active:
            self.publish_zero_velocity()


def main():
    rclpy.init()
    node = EmergencyStopServer()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
