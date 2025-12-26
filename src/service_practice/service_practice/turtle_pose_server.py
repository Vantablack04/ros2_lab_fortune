#!/usr/bin/env python

import rospy
from turtlesim.msg import Pose
from service_practice.srv import TurtlePose, TurtlePoseResponse

class TurtlePoseServer:
    def __init__(self):
        self.current_pose = None
        self.pose_sub = rospy.Subscriber('/turtle1/pose', Pose, self.pose_callback)
        self.service = rospy.Service('get_turtle_pose', TurtlePose, self.handle_pose_request)
        rospy.loginfo("Turtle Pose Server started")

    def pose_callback(self, data):
        self.current_pose = data

    def handle_pose_request(self, req):
        if self.current_pose is None:
            rospy.logwarn("No pose data received yet")
            return TurtlePoseResponse(0.0, 0.0, 0.0)
        
        rospy.loginfo("Returning turtle pose: x=%.2f, y=%.2f, theta=%.2f", 
                     self.current_pose.x, self.current_pose.y, self.current_pose.theta)
        
        return TurtlePoseResponse(self.current_pose.x, self.current_pose.y, self.current_pose.theta)

def main():
    rospy.init_node('turtle_pose_server')
    turtle_pose_server = TurtlePoseServer()
    rospy.spin()

if __name__ == "__main__":
    main()