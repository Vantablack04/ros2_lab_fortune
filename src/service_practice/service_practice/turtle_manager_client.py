#!/usr/bin/env python

import rospy
from service_practice.srv import TurtleManager, TurtleManagerRequest

class TurtleManagerClient:
    def __init__(self):
        rospy.wait_for_service('turtle_manager')
        self.turtle_manager = rospy.ServiceProxy('turtle_manager', TurtleManager)

    def spawn_turtle(self, name, x=5.0, y=5.0, theta=0.0):
        req = TurtleManagerRequest()
        req.command = "spawn"
        req.turtle_name = name
        req.x = x
        req.y = y
        req.theta = theta
        
        try:
            response = self.turtle_manager(req)
            rospy.loginfo("Spawn Result: %s", response.message)
            return response.success
        except rospy.ServiceException as e:
            rospy.logerr("Service call failed: %s", e)
            return False

    def list_turtles(self):
        req = TurtleManagerRequest()
        req.command = "list"
        
        try:
            response = self.turtle_manager(req)
            rospy.loginfo("List Result: %s", response.message)
            if response.turtle_list:
                rospy.loginfo("Active turtles: %s", response.turtle_list)
            return response.turtle_list
        except rospy.ServiceException as e:
            rospy.logerr("Service call failed: %s", e)
            return []

    def delete_turtle(self, name):
        req = TurtleManagerRequest()
        req.command = "delete"
        req.turtle_name = name
        
        try:
            response = self.turtle_manager(req)
            rospy.loginfo("Delete Result: %s", response.message)
            return response.success
        except rospy.ServiceException as e:
            rospy.logerr("Service call failed: %s", e)
            return False

def main():
    rospy.init_node('turtle_manager_client')
    client = TurtleManagerClient()
    
    # Test sequence
    rospy.sleep(1)
    
    # Spawn some turtles
    client.spawn_turtle("turtle2", 2.0, 2.0, 1.57)
    rospy.sleep(1)
    
    client.spawn_turtle("turtle3", 8.0, 8.0, 3.14)
    rospy.sleep(1)
    
    # Try to spawn duplicate (should fail)
    client.spawn_turtle("turtle2", 1.0, 1.0, 0.0)
    rospy.sleep(1)
    
    # List all turtles
    client.list_turtles()
    rospy.sleep(1)
    
    # Delete a turtle
    client.delete_turtle("turtle2")
    rospy.sleep(1)
    
    # List again to confirm
    client.list_turtles()

if __name__ == "__main__":
    main()