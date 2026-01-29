import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class MonitorNode(Node):
    def __init__(self):
        super().__init__("monitor_node")
        self.get_logger().info("Monitor Node Started")

        self.declare_parameter("battery_min", 33.0)
        self.declare_parameter("temp_max", 50.0)

        self.battery_sub = self.create_subscription(
            Float32, 
            "Battery_data", 
            self.check_battery_threshold, 
            10)
        self.temp_sub = self.create_subscription(
            Float32, 
            "Temperature_data", 
            self.check_temperature_threshold, 
            10)

    def check_battery_threshold(self, msg):
        battery_min = self.get_parameter("battery_min").get_parameter_value().double_value
        if msg.data < battery_min:
            self.get_logger().warn(f"Battery is low! Current: {msg.data:.2f} (Min: {battery_min})")
        
    def check_temperature_threshold(self, msg):
        temp_max = self.get_parameter("temp_max").get_parameter_value().double_value
        if msg.data > temp_max:
            self.get_logger().warn(f"Temperature is high! Current: {msg.data:.2f} (Max: {temp_max})")


def main():
    rclpy.init()
    node = MonitorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
