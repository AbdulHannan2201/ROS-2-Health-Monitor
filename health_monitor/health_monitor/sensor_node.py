import rclpy
from rclpy.node import Node 
from std_msgs.msg import Float32
import random

class Sensor(Node):
    def __init__(self):
        super().__init__("sensor_node")
        self.declare_parameter("publish_rate", 0.5)
        
        self.get_logger().info("Sensor Node Initialized")

        self.battery_publisher = self.create_publisher(Float32, "Battery_data", 10)
        self.temperature_publisher = self.create_publisher(Float32, "Temperature_data", 10)

        timer_period = self.get_parameter("publish_rate").get_parameter_value().double_value
        self.timer = self.create_timer(timer_period, self.callback)
        self.counter = 0

    def generate_data(self):
        battery = random.uniform(20.00, 100.00)
        temperature = random.uniform(20.00, 100.00)
        return battery, temperature

    def callback(self):
        msg_battery = Float32()
        msg_temperature = Float32()

        msg_battery.data, msg_temperature.data = self.generate_data()

        self.battery_publisher.publish(msg_battery)
        self.temperature_publisher.publish(msg_temperature)
        
        self.get_logger().info(f"Publishing: Battery={msg_battery.data:.2f}, Temp={msg_temperature.data:.2f}")
        self.counter += 1

def main():
    rclpy.init()
    node = Sensor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
