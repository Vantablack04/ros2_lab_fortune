#!/usr/bin/env python

import rospy
from service_practice.srv import TurtlePose

def get_turtle_pose():
    rospy.wait_for_service('get_turtle_pose')
    try:
        get_pose = rospy.ServiceProxy('get_turtle_pose', TurtlePose)
        response = get_pose()
        rospy.loginfo("Current Turtle Pose:")
        rospy.loginfo("  X: %.2f", response.x)
        rospy.loginfo("  Y: %.2f", response.y)
        rospy.loginfo("  Theta: %.2f radians", response.theta)
        return response
    except rospy.ServiceException as e:
        rospy.logerr("Service call failed: %s", e)

if __name__ == "__main__":
    rospy.init_node('turtle_pose_client')
    
    # Continuously get pose every 2 seconds
    rate = rospy.Rate(0.5)  # 0.5 Hz
    while not rospy.is_shutdown():
        get_turtle_pose()
        rate.sleep()