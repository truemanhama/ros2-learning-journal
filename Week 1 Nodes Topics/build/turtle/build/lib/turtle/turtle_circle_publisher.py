import rclpy
from geometry_msgs.msg import Twist, Pose
from rclpy.node import Node

class TurtleCirclePublisher(Node):
    def __init__(self):
        super().__init__('turtle_circle_publisher')
        self.publisher_ = self.create_publisher(
            Twist, 
            'turtle1/cmd_vel', 
            10
            )
        self.timer = self.create_timer(
            0.1, 
            self.publish_circle_command
            )

    def publish_circle_command(self):
        twist = Twist()
        twist.linear.x = 1.0  # Forward speed
        twist.angular.z = 1.0  # Angular speed for circular motion
        self.publisher_.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    turtle_circle_publisher = TurtleCirclePublisher()
    rclpy.spin(turtle_circle_publisher)
    turtle_circle_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()