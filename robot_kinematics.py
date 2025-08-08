import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# Arm segment lengths
L1, L2, L3 = 2, 2, 1.5

# Target position
target = np.array([2.5, 2.5, 1.5])

# Current joint angles
theta = np.array([0.0, 0.0, 0.0])  # Shoulder, elbow, wrist

# Initialize figure
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.set_zlim(0, 5)

# Plot line for the arm
line, = ax.plot([], [], [], 'o-', lw=4)

def forward_kinematics(theta):
    """Compute the (x, y, z) positions of each joint."""
    x0, y0, z0 = 0, 0, 0
    theta1, theta2, theta3 = theta

    x1 = L1 * np.cos(theta1)
    y1 = L1 * np.sin(theta1)
    z1 = 0

    x2 = x1 + L2 * np.cos(theta1 + theta2)
    y2 = y1 + L2 * np.sin(theta1 + theta2)
    z2 = z1

    x3 = x2
    y3 = y2
    z3 = z2 + L3 * np.sin(theta3)  # vertical lift from wrist

    return np.array([[x0, y0, z0], [x1, y1, z1], [x2, y2, z2], [x3, y3, z3]])

def inverse_kinematics(target):
    """Calculate joint angles to reach a target (x, y, z)."""
    x, y, z = target
    r = np.sqrt(x**2 + y**2)
    if r > L1 + L2:
        r = L1 + L2 - 0.01  # Prevent unreachable targets

    cos_angle2 = (r**2 - L1**2 - L2**2) / (2 * L1 * L2)
    cos_angle2 = np.clip(cos_angle2, -1.0, 1.0)
    theta2 = np.arccos(cos_angle2)

    k1 = L1 + L2 * np.cos(theta2)
    k2 = L2 * np.sin(theta2)
    theta1 = np.arctan2(y, x) - np.arctan2(k2, k1)

    theta3 = np.arcsin(z / L3) if abs(z / L3) <= 1 else 0.0

    return np.array([theta1, theta2, theta3])

def update(frame):
    global theta
    desired = inverse_kinematics(target)
    theta += 0.1 * (desired - theta)
    joints = forward_kinematics(theta)
    line.set_data(joints[:, 0], joints[:, 1])
    line.set_3d_properties(joints[:, 2])
    return line,

def on_click(event):
    if event.inaxes != ax:
        return
    global target
    x_click = event.xdata
    y_click = event.ydata
    z_click = 1.5  # fixed z height
    target = np.array([x_click, y_click, z_click])

fig.canvas.mpl_connect('button_press_event', on_click)

ani = FuncAnimation(fig, update, frames=200, interval=50, blit=False)
plt.show()
