#!/usr/bin/env python

import rospy
from service_practice.srv import AddTwoInts, AddTwoIntsRequest

def add_two_ints_client(x, y):
    rospy.wait_for_service('add_two_ints')
    try:
        add_two_ints = rospy.ServiceProxy('add_two_ints', AddTwoInts)
        req = AddTwoIntsRequest()
        req.a = x
        req.b = y
        resp = add_two_ints(req)
        return resp.sum, resp.message
    except rospy.ServiceException as e:
        print("Service call failed: %s" % e)

if __name__ == "__main__":
    # Test cases
    test_cases = [
        (5, 3),
        (10, 0),  # Division by zero test
        (0, 0),   # Both zero test
        (150, 200), # Multiplication test
        (2, 8)    # Subtraction test
    ]
    
    for a, b in test_cases:
        rospy.loginfo("Requesting %d + %d", a, b)
        result, message = add_two_ints_client(a, b)
        rospy.loginfo("Result: %d, Message: %s", result, message)
        rospy.sleep(1)