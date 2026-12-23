# ROS 2 Pick and Place

A small demonstration of vision-guided Cartesian waypoint generation and ROS 2 pose publication, related to my robotics laboratory experience with ROS 2 robot-arm control and camera-based pick and place.

## Pipeline

1. Detect the centroid of a colored object in a synthetic image.
2. Calibrate image coordinates against three noncollinear workspace points using an affine transform.
3. Create an approach, descend, grasp, lift, transfer, lower, release and retreat sequence with vertical clearance.
4. Publish a PoseArray preview to a ROS 2 visualization topic.

![Illustrative image calibration and Cartesian preview](preview.png)

## Offline run

```bash
python -m pip install -r requirements.txt
python vision_demo.py
```

## ROS 2 preview

In an existing ROS 2 environment with Python bindings and geometry_msgs available, source the ROS environment and run:

```bash
python preview_node.py
ros2 topic echo /portfolio/pick_place_preview
```

These two commands run in separate, sourced terminals. The publisher emits poses only, never a trajectory or command to real hardware. The grasp flags in the offline sequence are conceptual, not gripper actuation signals. The synthetic marker uses exact RGB matching and a planar affine calibration; real images require robust segmentation and calibration.

The offline sequence and centroid checks were run. The ROS 2 node itself has not been exercised in a ROS 2 environment in this edition.

## Provenance

A newly implemented, AI-assisted illustrative example based on the skills used in coursework and research. No course lab solution, robot configuration, starter code or actual calibration data are distributed.
