import rclpy

from rclpy.node import Node

from uav_msgs.msg import BattleState
from uav_msgs.srv import SetMode


class BattleServer(Node):

    def __init__(self):

        super().__init__('battle_server')

        self.mode = 0

        self.publisher = self.create_publisher(
            BattleState,
            '/battle_state',
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.publish_state
        )

        self.service = self.create_service(
            SetMode,
            '/set_mode',
            self.set_mode_callback
        )

    def publish_state(self):

        msg = BattleState()

        msg.mode = self.mode

        msg.uav1_active = True

        msg.target_detected = False

        msg.timestamp = self.get_clock().now().to_msg()

        self.publisher.publish(msg)

    def set_mode_callback(self, request, response):

        self.mode = request.mode

        response.success = True

        response.message = f"Mode changed to {self.mode}"

        return response


def main():

    rclpy.init()

    node = BattleServer()

    rclpy.spin(node)

    rclpy.shutdown()
