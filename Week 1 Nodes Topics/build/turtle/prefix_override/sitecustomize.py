import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/trueman/ros2_ws/src/ros2-learning-journal/Week 1 Nodes Topics/install/turtle'
