from launch import LaunchDescription
from launch_ros.actions import Node


# launchとは?
# 複数のノードを同時に起動させるなどのために専用のスクリプトを用意して実行できる機能。
# この例では、ros2 launch py_pubsub pubsub.launch.pyで実行

def generate_launch_description():
  talker = Node(
    package='py_pubsub',
    executable='talker',
    name='talker',
    output='screen',
  )

  listener = Node(
    package='py_pubsub',
    executable='listener',
    name='listener',
    output='screen',
  )

  return LaunchDescription([
    talker,
    listener,
  ])