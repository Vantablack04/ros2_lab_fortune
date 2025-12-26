#!/usr/bin/env python

import rospy
from turtlesim.srv import Spawn, Kill
from service_practice.srv import TurtleManager, TurtleManagerResponse

class TurtleManagerServer:
    def __init__(self):
        self.active_turtles = {}  # Dictionary to track turtle names and positions
        
        # Wait for required services
        rospy.wait_for_service('/spawn')
        rospy.wait_for_service('/kill')
        
        self.spawn_turtle = rospy.ServiceProxy('/spawn', Spawn)
        self.kill_turtle = rospy.ServiceProxy('/kill', Kill)
        
        self.service = rospy.Service('turtle_manager', TurtleManager, self.handle_turtle_manager)
        rospy.loginfo("Turtle Manager Server started")

    def handle_turtle_manager(self, req):
        response = TurtleManagerResponse()
        
        if req.command == "spawn":
            response = self.spawn_turtle_handler(req)
        elif req.command == "list":
            response = self.list_turtles_handler(req)
        elif req.command == "delete":
            response = self.delete_turtle_handler(req)
        else:
            response.success = False
            response.message = f"Unknown command: {req.command}"
        
        return response

    def spawn_turtle_handler(self, req):
        response = TurtleManagerResponse()
        
        # Check if turtle name is provided
        if not req.turtle_name:
            response.success = False
            response.message = "Turtle name is required for spawn command"
            return response
        
        # Check for duplicates (Bonus feature)
        if req.turtle_name in self.active_turtles:
            response.success = False
            response.message = f"Turtle '{req.turtle_name}' already exists"
            return response
        
        try:
            # Spawn the turtle
            spawn_resp = self.spawn_turtle(
                x=req.x if req.x != 0 else 5.0,
                y=req.y if req.y != 0 else 5.0,
                theta=req.theta if req.theta != 0 else 0.0,
                name=req.turtle_name
            )
            
            if spawn_resp.name:
                # Store turtle information
                self.active_turtles[req.turtle_name] = {
                    'x': req.x,
                    'y': req.y,
                    'theta': req.theta
                }
                response.success = True
                response.message = f"Turtle '{req.turtle_name}' spawned successfully"
                rospy.loginfo(response.message)
            else:
                response.success = False
                response.message = "Failed to spawn turtle"
                
        except rospy.ServiceException as e:
            response.success = False
            response.message = f"Service call failed: {e}"
        
        response.turtle_list = list(self.active_turtles.keys())
        return response

    def list_turtles_handler(self, req):
        response = TurtleManagerResponse()
        response.success = True
        response.message = f"Found {len(self.active_turtles)} active turtles"
        response.turtle_list = list(self.active_turtles.keys())
        
        rospy.loginfo("Active turtles: %s", response.turtle_list)
        return response

    def delete_turtle_handler(self, req):
        response = TurtleManagerResponse()
        
        if not req.turtle_name:
            response.success = False
            response.message = "Turtle name is required for delete command"
            return response
        
        if req.turtle_name not in self.active_turtles:
            response.success = False
            response.message = f"Turtle '{req.turtle_name}' not found"
            return response
        
        try:
            # Kill the turtle (turtlesim expects just the name)
            self.kill_turtle(req.turtle_name)
            
            # Remove from active turtles
            del self.active_turtles[req.turtle_name]
            
            response.success = True
            response.message = f"Turtle '{req.turtle_name}' deleted successfully"
            rospy.loginfo(response.message)
            
        except rospy.ServiceException as e:
            response.success = False
            response.message = f"Service call failed: {e}"
        
        response.turtle_list = list(self.active_turtles.keys())
        return response

def main():
    rospy.init_node('turtle_manager_server')
    turtle_manager = TurtleManagerServer()
    rospy.loginfo("Turtle Manager is ready to handle requests")
    rospy.spin()

if __name__ == "__main__":
    main()