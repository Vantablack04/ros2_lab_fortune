cmake_minimum_required(VERSION 3.8)
project(custom_interfaces)

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(action_msgs REQUIRED)

# Generate interfaces
rosidl_generate_interfaces(${PROJECT_NAME}
  "action/ChargeBattery.action"
  "srv/AddTwoInts.srv"
  "srv/EmergencyStop.srv"
  "srv/TurtleManager.srv"
  "srv/TurtlePose.srv"
  DEPENDENCIES action_msgs
)

ament_package()
