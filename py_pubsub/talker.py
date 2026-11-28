import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Talker(Node):
  def __init__(self):
    super().__init__('talker')
    self.publisher = self.create_publisher(
      String, # 通信で使用する型
      'chatter', # トピック名
      10
    )
    self.count = 0
    self.timer = self.create_timer(0.5, self.publish_message) # 定期実行

  def publish_message(self):
    msg = String()
    msg.data = f'talkerは発信しました: {self.count}'
    self.publisher.publish(msg)
    self.get_logger().info(f'Publishしました: "{msg.data}"')
    self.count += 1


def main(args=None):
  rclpy.init(args=args)
  node = Talker()
  rclpy.spin(node)
  node.destroy_node()
  rclpy.shutdown()


if __name__ == '__main__':
    main()
