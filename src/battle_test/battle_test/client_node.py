import rclpy

from rclpy.node import Node

from uav_msgs.msg import BattleState
from uav_msgs.srv import SetMode


class BattleClient(Node):

    def __init__(self):

        super().__init__('battle_client')

        self.sub = self.create_subscription(
            BattleState,
            '/battle_state',
            self.callback,
            10
        )

        self.client = self.create_client(
            SetMode,
            '/set_mode'
        )

    def callback(self,msg):

        self.get_logger().info(
            f"mode={msg.mode}"
        )


def main():

    rclpy.init()

    node = BattleClient()

    rclpy.spin(node)

    rclpy.shutdown()
