import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from robo_interfaces.action import Fibonacci

class SimpleActionClient(Node):

    def __init__(self):
        super().__init__('simple_action_client')
        self.action_client = ActionClient(
            self,
            Fibonacci,
            'fibonacci'
        )
        self.get_logger().info('Waiting for action server...')
        self.action_client.wait_for_server()
        self.send_goal(10)

    def send_goal(self, order):
        goal = Fibonacci.Goal()
        goal.order = order
        future = self.action_client.send_goal_async(
            goal,
            feedback_callback=self.feedback_callback
        )
        future.add_done_callback(self.response_callback)

    def response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return
        self.get_logger().info('Goal accepted :)')
        future = goal_handle.get_result_async()
        future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.sequence}')
        rclpy.shutdown()

    def feedback_callback(self, feedback_message):
        self.get_logger().info(
            f'Received feedback: {feedback_message.feedback.partial_sequence}'
        )

def main():
    rclpy.init()
    action_client = SimpleActionClient()
    rclpy.spin(action_client)

if __name__ == '__main__':
    main()