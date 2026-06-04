#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class MySubscriber(Node):

    def __init__(self):

        super().__init__('my_subscriber')

        self.count = 0

        self.subscription = self.create_subscription(
            String,
            '/my_topic',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):

        self.count += 1

        self.get_logger().info(
            f'Count={self.count} | Message="{msg.data}"'
        )


def main(args=None):

    rclpy.init(args=args)

    node = MySubscriber()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()
