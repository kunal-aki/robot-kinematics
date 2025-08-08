# 3D Simulated Robotic Arm with Inverse Kinematics

This project is a Python-based simulation of a 3D robotic arm with three joints,  
built using Matplotlib for visualization and NumPy for calculations.  
It demonstrates how inverse kinematics can be applied to move a robotic arm smoothly toward a user-selected target point.

## Description

In this simulation, a robotic arm is displayed in a 3D space with three movable joints.  
The arm’s base is fixed at the origin, and its segments are connected in a chain.  
When the user clicks a point on the plot, the arm calculates how to position each joint so that its end effector (tip) reaches the target.

The movement is achieved through **inverse kinematics** — a mathematical method for determining the joint angles needed to position the end effector at a desired point in space.  
The simulation interpolates the motion so that the arm moves gradually toward the target instead of snapping instantly.

The simulation visually shows:
- A 3D grid as the environment
- The robotic arm’s base, joints, and segments
- Smooth movement from the current position to the new target

## Features

- Fully simulated 3D robotic arm with three joints
- Click-based target selection for intuitive control
- Inverse kinematics calculations for realistic movement
- Smooth animation toward target points
- Adjustable arm segment lengths
- Built entirely in Python with Matplotlib and NumPy
