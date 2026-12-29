#!/usr/bin/env python3
"""
Gestionnaire de tortues : un service « turtle_manager » qui s'appuie lui-même
sur les services /spawn et /kill de turtlesim.

Commandes : "spawn" (refuse les doublons), "list" et "delete".
Les callbacks sont asynchrones : le serveur attend la réponse de turtlesim
avec « await » sans bloquer l'exécuteur. Les clients /spawn et /kill sont
dans leur propre groupe de callbacks : dans le groupe par défaut, leur réponse
attendrait la fin du service en cours, qui l'attend lui-même (interblocage).
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from rclpy.node import Node
from turtlesim.srv import Kill, Spawn

from custom_interfaces.srv import TurtleManager


class TurtleManagerServer(Node):
    def __init__(self):
        super().__init__('turtle_manager_server')
        self.active_turtles = {}  # nom -> pose d'apparition

        clients = MutuallyExclusiveCallbackGroup()
        self.spawn_cli = self.create_client(Spawn, '/spawn', callback_group=clients)
        self.kill_cli = self.create_client(Kill, '/kill', callback_group=clients)
        for cli in (self.spawn_cli, self.kill_cli):
            while not cli.wait_for_service(timeout_sec=1.0):
                self.get_logger().info(f'Waiting for {cli.srv_name}...')

        self.srv = self.create_service(TurtleManager, 'turtle_manager', self.handle_turtle_manager)
        self.get_logger().info('Turtle Manager is ready to handle requests')

    async def handle_turtle_manager(self, request, response):
        if request.command == 'spawn':
            await self.spawn_turtle(request, response)
        elif request.command == 'list':
            response.success = True
            response.message = f'Found {len(self.active_turtles)} active turtles'
            self.get_logger().info(f'Active turtles: {list(self.active_turtles)}')
        elif request.command == 'delete':
            await self.delete_turtle(request, response)
        else:
            response.success = False
            response.message = f'Unknown command: {request.command}'
        response.turtle_list = list(self.active_turtles)
        return response

    async def spawn_turtle(self, request, response):
        name = request.turtle_name
        if not name:
            response.success, response.message = False, 'Turtle name is required for spawn command'
            return
        if name in self.active_turtles:
            response.success, response.message = False, f"Turtle '{name}' already exists"
            return

        spawn = Spawn.Request()
        spawn.x = request.x if request.x != 0 else 5.0
        spawn.y = request.y if request.y != 0 else 5.0
        spawn.theta = request.theta
        spawn.name = name
        result = await self.spawn_cli.call_async(spawn)
        if result is not None and result.name:
            self.active_turtles[name] = {'x': spawn.x, 'y': spawn.y, 'theta': spawn.theta}
            response.success, response.message = True, f"Turtle '{name}' spawned successfully"
            self.get_logger().info(response.message)
        else:
            response.success, response.message = False, 'Failed to spawn turtle'

    async def delete_turtle(self, request, response):
        name = request.turtle_name
        if not name:
            response.success, response.message = False, 'Turtle name is required for delete command'
            return
        if name not in self.active_turtles:
            response.success, response.message = False, f"Turtle '{name}' not found"
            return

        kill = Kill.Request()
        kill.name = name
        await self.kill_cli.call_async(kill)
        del self.active_turtles[name]
        response.success, response.message = True, f"Turtle '{name}' deleted successfully"
        self.get_logger().info(response.message)


def main():
    rclpy.init()
    node = TurtleManagerServer()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
