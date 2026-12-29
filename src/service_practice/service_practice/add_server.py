#!/usr/bin/env python3
"""
Serveur « add_two_ints » : additionne deux entiers, avec quelques variantes
pour s'exercer à la logique côté serveur (multiplication au-delà de 100,
soustraction quand a < b, cas particuliers quand b vaut 0).
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from custom_interfaces.srv import AddTwoInts


class AddTwoIntsServer(Node):
    def __init__(self):
        super().__init__('add_two_ints_server')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.handle_add_two_ints)
        self.get_logger().info('Ready to add two ints.')

    def handle_add_two_ints(self, request, response):
        a, b = request.a, request.b
        self.get_logger().info(f'Received request: {a} + {b}')

        if a == 0 and b == 0:
            response.sum, response.message = 0, 'Both numbers are zero'
            return response

        # Cas d'école : on traite b = 0 comme une « division par zéro »
        if b == 0:
            response.sum, response.message = 0, 'Error: Division by zero attempted'
            return response

        result, message = a + b, 'Addition successful'
        if a > 100 and b > 100:
            result, message = a * b, 'Multiplication performed (both numbers > 100)'
        elif a < b:
            result, message = b - a, 'Subtraction performed (b - a)'

        response.sum, response.message = result, message
        return response


def main():
    rclpy.init()
    node = AddTwoIntsServer()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
