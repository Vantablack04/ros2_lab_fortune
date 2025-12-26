#!/usr/bin/env python

import rospy
from service_practice.srv import EmergencyStop, EmergencyStopRequest
import threading
import time

class EmergencyStopClient:
    def __init__(self):
        rospy.wait_for_service('emergency_stop')
        self.emergency_stop = rospy.ServiceProxy('emergency_stop', EmergencyStop)

    def send_command(self, command):
        req = EmergencyStopRequest()
        req.command = command
        
        try:
            response = self.emergency_stop(req)
            rospy.loginfo("Emergency Stop Response: %s", response.message)
            return response.success, response.message
        except rospy.ServiceException as e:
            rospy.logerr("Service call failed: %s", e)
            return False, str(e)

def simulate_teleop():
    """Simulate a teleoperation node that keeps moving the turtle"""
    import random
    cmd_vel_pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(10)  # 10 Hz
    
    rospy.loginfo("Starting simulated teleop node...")
    
    while not rospy.is_shutdown():
        # Generate random movement commands
        twist_msg = Twist()
        twist_msg.linear.x = random.uniform(0.5, 2.0)
        twist_msg.angular.z = random.uniform(-1.0, 1.0)
        
        cmd_vel_pub.publish(twist_msg)
        rate.sleep()

def main():
    rospy.init_node('emergency_stop_client')
    client = EmergencyStopClient()
    
    # Start simulated teleop in a separate thread
    teleop_thread = threading.Thread(target=simulate_teleop)
    teleop_thread.daemon = True
    teleop_thread.start()
    
    rospy.loginfo("Emergency Stop Client started")
    rospy.loginfo("Commands: 'stop', 'reset', 'status'")
    
    # Test sequence
    rospy.sleep(2)
    
    # Check status
    client.send_command("status")
    rospy.sleep(1)
    
    # Activate emergency stop
    client.send_command("stop")
    rospy.sleep(3)
    
    # Check status again
    client.send_command("status")
    rospy.sleep(1)
    
    # Reset emergency stop
    client.send_command("reset")
    rospy.sleep(2)
    
    # Final status check
    client.send_command("status")

if __name__ == "__main__":
    main()