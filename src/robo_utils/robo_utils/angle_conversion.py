#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from tf_transformations import quaternion_from_euler, euler_from_quaternion
from robo_interfaces.srv import EulerToQuaternion, QuaternionToEuler

class AnglesConverter(Node):

    def __init__(self):
        super().__init__('angle_conversion_service_server')
        self.euler_to_quaternion = self.create_service(
            EulerToQuaternion,
            'euler_to_quaternion',
            self.euler_to_quaternion_callback
        )
        self.quaternion_to_euler = self.create_service(
            QuaternionToEuler,
            'quaternion_to_euler',
            self.quaternion_to_euler_callback
        )
        self.get_logger().info('Angle conversion services are ready')

    def euler_to_quaternion_callback(self, request, response):
        self.get_logger().info(
            f'Converting Euler angles: roll={request.roll}, '
            f'pitch={request.pitch}, yaw={request.yaw}'
        )
        (response.x, response.y, response.z, response.w) = quaternion_from_euler(
            request.roll, request.pitch, request.yaw
        )
        self.get_logger().info(
            f'Corresponding quaternion: x={response.x}, y={response.y}, '
            f'z={response.z}, w={response.w}'
        )
        return response

    def quaternion_to_euler_callback(self, request, response):
        self.get_logger().info(
            f'Converting quaternion: x={request.x}, y={request.y}, '
            f'z={request.z}, w={request.w}'
        )
        (response.roll, response.pitch, response.yaw) = euler_from_quaternion(
            [request.x, request.y, request.z, request.w]
        )
        self.get_logger().info(
            f'Corresponding Euler angles: roll={response.roll}, '
            f'pitch={response.pitch}, yaw={response.yaw}'
        )
        return response
    
def main():
    rclpy.init()
    angles_converter = AnglesConverter()
    rclpy.spin(angles_converter)
    angles_converter.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()