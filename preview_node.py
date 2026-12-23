"""ROS 2 visualization-only publisher of a synthetic waypoint sequence."""
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseArray, Pose
from vision_demo import demo

class Preview(Node):
    def __init__(self):
        super().__init__("pick_place_preview")
        self.pub=self.create_publisher(PoseArray,"portfolio/pick_place_preview",10)
        _,_,self.steps=demo()
        self.timer=self.create_timer(1.,self.publish)
    def publish(self):
        msg=PoseArray();msg.header.frame_id="world";msg.header.stamp=self.get_clock().now().to_msg()
        for step in self.steps:
            p=Pose()
            p.position.x,p.position.y,p.position.z=step.xyz
            p.orientation.w=1.
            msg.poses.append(p)
        self.pub.publish(msg)

def main():
    rclpy.init()
    node=Preview()
    try: rclpy.spin(node)
    except KeyboardInterrupt: pass
    finally:
        node.destroy_node()
        if rclpy.ok():rclpy.shutdown()
if __name__=="__main__":main()
