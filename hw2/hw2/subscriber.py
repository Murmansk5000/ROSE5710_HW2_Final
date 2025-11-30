import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import math
from geometry_msgs.msg import TransformStamped

# Import SOARM101 class
from hw1_finished.SOARM101 import SOARM101  

class IKSubscriber(Node):
    def __init__(self):
        super().__init__('ik_subscriber')
        self.subscription = self.create_subscription(
            TransformStamped,
            '/hw2_q1_tf2_<SID>',
            self.listener_callback,
            10)
        self.publisher_analytical = self.create_publisher(Float64MultiArray, '/hw2_q1_ana_<SID>', 10)
        self.publisher_numerical = self.create_publisher(Float64MultiArray, '/hw2_q1_num_<SID>', 10)
        # Initialize SOARM101
        self.arm = SOARM101()


    def listener_callback(self, msg):
        quaternion = msg.transform.rotation
        position = msg.transform.translation
        
        angles_analytical = self.arm.inverse_kinematics_analytical(quaternion, position)
        self.publisher_analytical.publish(Float64MultiArray(data=angles_analytical))

        angles_numerical = self.arm.inverse_kinematics_numerical(quaternion, position)
        self.publisher_numerical.publish(Float64MultiArray(data=angles_numerical))

def main(args=None):
    rclpy.init(args=args)
    node = IKSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()