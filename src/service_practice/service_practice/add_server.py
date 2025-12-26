#!/usr/bin/env python

import rospy
from service_practice.srv import AddTwoInts, AddTwoIntsResponse

def handle_add_two_ints(req):
    rospy.loginfo("Received request: %d + %d", req.a, req.b)
    
    if req.b == 0 and req.a == 0:
        return AddTwoIntsResponse(0, "Both numbers are zero")
    
    # Handle division by zero scenario
    if req.b == 0:
        return AddTwoIntsResponse(0, "Error: Division by zero attempted")
    
    # This service primarily adds, but we can demonstrate other operations
    result = req.a + req.b
    message = "Addition successful"
    
    # Bonus: Demonstrate different operations based on input
    if req.a > 100 and req.b > 100:
        result = req.a * req.b
        message = "Multiplication performed (both numbers > 100)"
    elif req.a < req.b:
        result = req.b - req.a
        message = "Subtraction performed (b - a)"
    
    return AddTwoIntsResponse(result, message)

def add_two_ints_server():
    rospy.init_node('add_two_ints_server')
    s = rospy.Service('add_two_ints', AddTwoInts, handle_add_two_ints)
    rospy.loginfo("Ready to add two ints.")
    rospy.spin()

if __name__ == "__main__":
    add_two_ints_server()