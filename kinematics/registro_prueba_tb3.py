import csv
import math
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from sensor_msgs.msg import JointState


def quat_to_yaw(q):
    """Convierte cuaternión (x, y, z, w) a ángulo yaw [rad] sin dependencias extra."""
    siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
    cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
    return math.atan2(siny_cosp, cosy_cosp)


class TB3KinematicLogger(Node):
    def __init__(self, v_cmd=0.15, w_cmd=0.0, duration=4.0, filename='prueba_real_tb3.csv'):
        super().__init__('tb3_kinematic_logger')
        self.v_cmd = v_cmd
        self.w_cmd = w_cmd
        self.duration = duration
        self.filename = filename

        self.pub_cmd = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub_odom = self.create_subscription(Odometry, '/odom', self.odom_cb, 10)
        self.sub_joints = self.create_subscription(JointState, '/joint_states', self.joints_cb, 10)

        self.odom_init = None
        self.x, self.y, self.th = 0.0, 0.0, 0.0
        self.w_left, self.w_right = 0.0, 0.0
        self.data = []
        self.start_time = None
        self.done = False

        # Control y muestreo a 20 Hz (dt = 0.05 s)
        self.timer = self.create_timer(0.05, self.loop)
        self.get_logger().info('Esperando /odom y /joint_states para iniciar ensayo...')

    def odom_cb(self, msg):
        x = msg.pose.pose.position.x
        y = msg.pose.pose.position.y
        th = quat_to_yaw(msg.pose.pose.orientation)

        if self.odom_init is None:
            self.odom_init = (x, y, th)
            return

        # Referencia relativa al punto de arranque del ensayo
        x0, y0, th0 = self.odom_init
        dx, dy = x - x0, y - y0
        self.x = dx * math.cos(-th0) - dy * math.sin(-th0)
        self.y = dx * math.sin(-th0) + dy * math.cos(-th0)
        self.th = math.atan2(math.sin(th - th0), math.cos(th - th0))

    def joints_cb(self, msg):
        if len(msg.velocity) >= 2 and len(msg.name) >= 2:
            for name, vel in zip(msg.name, msg.velocity):
                if 'left' in name:
                    self.w_left = vel
                elif 'right' in name:
                    self.w_right = vel

    def send_vel(self, v, w):
        cmd = Twist()
        cmd.linear.x = float(v)
        cmd.angular.z = float(w)
        self.pub_cmd.publish(cmd)

    def loop(self):
        if self.odom_init is None or self.done:
            return

        if self.start_time is None:
            self.start_time = time.monotonic()
            self.get_logger().info(f'Iniciando ensayo: v={self.v_cmd} m/s, w={self.w_cmd} rad/s por {self.duration} s')

        t = time.monotonic() - self.start_time

        if t <= self.duration:
            self.send_vel(self.v_cmd, self.w_cmd)
            self.data.append([t, self.x, self.y, self.th, self.w_left, self.w_right, self.v_cmd, self.w_cmd])
        else:
            # Detención segura
            for _ in range(5):
                self.send_vel(0.0, 0.0)
            self.save_csv()
            self.done = True
            self.get_logger().info(f'Ensayo terminado. Datos guardados en {self.filename}. Ya puedes medir con flexómetro.')
            rclpy.shutdown()

    def save_csv(self):
        with open(self.filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['t', 'x_odom', 'y_odom', 'theta_odom', 'w_left', 'w_right', 'v_cmd', 'w_cmd'])
            writer.writerows(self.data)


def main():
    rclpy.init()
    node = TB3KinematicLogger(v_cmd=0.15, w_cmd=0.0, duration=4.0)
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.send_vel(0.0, 0.0)
    finally:
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()


if __name__ == '__main__':
    main()