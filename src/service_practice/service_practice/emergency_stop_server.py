#!/usr/bin/env python

import rospy
from geometry_msgs.msg import Twist
from service_practice.srv import EmergencyStop, EmergencyStopResponse

class EmergencyStopServer:
    def __init__(self):
        self.emergency_stop_active = False
        self.cmd_vel_pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
        
        self.emergency_service = rospy.Service('emergency_stop', EmergencyStop, self.handle_emergency_stop)
        rospy.loginfo("Emergency Stop Server started")
        
        # Safety check - publish zero velocity periodically
        self.safety_timer = rospy.Timer(rospy.Duration(0.1), self.safety_callback)

    def handle_emergency_stop(self, req):
        response = EmergencyStopResponse()
        
        if req.command == "stop":
            if not self.emergency_stop_active:
                self.emergency_stop_active = True
                self.publish_zero_velocity()
                response.success = True
                response.message = "EMERGENCY STOP ACTIVATED - All movement stopped"
                rospy.logwarn(response.message)
            else:
                response.success = True
                response.message = "Emergency stop already active"
                
        elif req.command == "reset":
            if self.emergency_stop_active:
                self.emergency_stop_active = False
                response.success = True
                response.message = "Emergency stop reset - Normal operation resumed"
                rospy.loginfo(response.message)
            else:
                response.success = True
                response.message = "No active emergency stop to reset"
                
        elif req.command == "status":
            status = "ACTIVE" if self.emergency_stop_active else "INACTIVE"
            response.success = True
            response.message = f"Emergency stop status: {status}"
            
        else:
            response.success = False
            response.message = f"Unknown command: {req.command}. Use 'stop', 'reset', or 'status'"
        
        return response

    def publish_zero_velocity(self):
        """Publish zero velocity command"""
        stop_msg = Twist()
        stop_msg.linear.x = 0.0
        stop_msg.angular.z = 0.0
        self.cmd_vel_pub.publish(stop_msg)

    def safety_callback(self, event):
        """Periodic safety check - if emergency stop is active, ensure zero velocity"""
        if self.emergency_stop_active:
            self.publish_zero_velocity()

def main():
    rospy.init_node('emergency_stop_server')
    emergency_stop = EmergencyStopServer()
    rospy.loginfo("Emergency Stop System is ready")
    rospy.spin()

if __name__ == "__main__":
    main()