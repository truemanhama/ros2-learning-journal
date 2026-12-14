# Nodes Topics and CLI 

## Nodes 
A ROS2 system is made up of programs called nodes. Nodes have a specific function. That function could be to read a sensor value, planning a path or even driving motors. It's almost like a function in code but with a very specific task. 
Nodes communicate through channels (topics - not sure if there' any other way). The full picture of the nodes and topics is called a ROS graph. 

First exercise was launching turtle sim and using keyboard keys to control it. The main idea is that these are 2 separate nodes communicating with each other based on the input from the keyboard. 

In terminal 1: `ros2 run turtlesim turtlesim_node` (the simulator, which is one node)
Terminal 2: `ros2 run turtlesim turtle_teleop_key` (a second node). Click into this terminal and use the arrow keys to drive the turtle.

## Topics 
A topic is the channel that nodes use to communicate. It is a named channel e.g. `/turtle1/cmd_vel`.
A message is the data sent via a topic. Each message has a **type** and this type fixeds the fields that each message should have or contains e.g Twist containts linear and angular velocity components each with x y ad z

