import os
from glob import glob

from setuptools import find_packages, setup

package_name = 'py_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

        # launch用
        (
            os.path.join('share', package_name, 'launch'),
            glob(os.path.join('launch', '*.launch.py')),
        ),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='taisei',
    maintainer_email='taisei@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [ # ノードをここに増やす
	      'talker = py_pubsub.talker:main',
          'listener = py_pubsub.listener:main',
        ],
    },
)


# セットアップコマンド
# ros2 pkg create パッケージ名 --build-type ament_python --dependencies rclpy std_msgs
#
# ビルドコマンド
# cd ~/ros2_lyrical
# colcon build --packages-select パッケージ名

# 実行
# ros2 run パッケージ名
# またはlaunchなら
# ros2 launch パッケージ名 launch用スクリプトのファイル名
