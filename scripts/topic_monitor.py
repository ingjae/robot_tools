#!/usr/bin/env python3
"""Simple topic monitoring tool."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class TopicMonitor(Node):
    """Monitor and log messages from a topic."""

    def __init__(self):
        super().__init__('topic_monitor')

        self.declare_parameter('topic_name', 'robot_status')
        topic_name = self.get_parameter('topic_name').value

        self.subscription = self.create_subscription(
            String, topic_name, self.listener_callback, 10
        )

        self.message_count = 0
        self.get_logger().info(f'Monitoring topic: {topic_name}')

    def listener_callback(self, msg: String):
        """Log received messages."""
        self.message_count += 1
        self.get_logger().info(f'[{self.message_count}] {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = TopicMonitor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.get_logger().info(
            f'Total messages received: {node.message_count}'
        )
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
