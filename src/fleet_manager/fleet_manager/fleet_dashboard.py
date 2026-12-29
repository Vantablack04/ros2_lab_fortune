#!/usr/bin/env python3

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from fleet_interfaces.srv import GetFleetStatus
import time


class FleetDashboard(Node):
    def __init__(self):
        super().__init__('fleet_dashboard')
        self.client = self.create_client(GetFleetStatus, 'get_fleet_status')
        
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('⏳ Waiting for fleet status service...')
        
        self.timer = self.create_timer(2.0, self.update_dashboard)
    
    def update_dashboard(self):
        request = GetFleetStatus.Request()
        request.include_offline_robots = True
        request.robot_type_filter = ''
        
        future = self.client.call_async(request)
        future.add_done_callback(self.dashboard_callback)
    
    def dashboard_callback(self, future):
        try:
            response = future.result()
            self.display_dashboard(response)
        except Exception as e:
            self.get_logger().error(f'❌ Failed to get fleet status: {e}')
    
    def display_dashboard(self, status):
        # Calculate battery status emoji
        battery_emoji = "🔴"  # red
        if status.average_battery_level > 70:
            battery_emoji = "🟢"  # green
        elif status.average_battery_level > 30:
            battery_emoji = "🟡"  # yellow
        
        operational_emoji = "✅" if status.operational_robots == status.total_robots else "⚠️"
        
        # Clear screen and display dashboard
        print("\033[2J\033[H")  # Clear terminal
        print("╔══════════════════════════════════════╗")
        print("║      FLEET HEALTH DASHBOARD          ║")
        print("╠══════════════════════════════════════╣")
        print(f"║ Total Robots:      {status.total_robots:<3}             ║")
        print(f"║ Operational:       {status.operational_robots:<3} {operational_emoji}              ║")
        print(f"║ On Task:           {status.robots_on_task:<3}             ║")
        print(f"║ Charging:          {status.robots_charging:<3}             ║")
        print(f"║ With Errors:       {status.robots_with_errors:<3}             ║")
        print(f"║ Avg Battery:       {status.average_battery_level:.0f}% {battery_emoji}           ║")
        print("╚══════════════════════════════════════╝")
        print(f"Robot IDs: {', '.join(status.robot_ids)}")


def main(args=None):
    rclpy.init(args=args)
    node = FleetDashboard()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()