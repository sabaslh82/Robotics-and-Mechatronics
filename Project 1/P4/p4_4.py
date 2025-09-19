import cv2
import mediapipe as mp
import numpy as np
import math
from scipy.spatial.transform import Rotation as R
import matplotlib.pyplot as plt

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

# Function to calculate rotation matrix
def calculate_rotation_matrix(angle_x, angle_y):
    rotation_matrix_x = np.array([[1, 0, 0],
                                   [0, math.cos(math.radians(angle_x)), -math.sin(math.radians(angle_x))],
                                   [0, math.sin(math.radians(angle_x)), math.cos(math.radians(angle_x))]])

    rotation_matrix_y = np.array([[math.cos(math.radians(angle_y)), 0, math.sin(math.radians(angle_y))],
                                   [0, 1, 0],
                                   [-math.sin(math.radians(angle_y)), 0, math.cos(math.radians(angle_y))]])

    combined_rotation_matrix = np.dot(rotation_matrix_x, rotation_matrix_y)
    return combined_rotation_matrix


VIDEO_FILES = ['d:/project1_mechatronic/Taha_frontal.mp4', 'd:/project1_mechatronic/Taha_lateral.mp4']
BG_COLOR = (192, 192, 192) 


timestamps = []
theta_x_values = []
theta_y_values = []
quaternion_values = []


with mp_pose.Pose(
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5) as pose:

    for idx, file in enumerate(VIDEO_FILES):
        cap = cv2.VideoCapture(file)

        while cap.isOpened():
            success, image = cap.read()
            if not success:
                print("End of video.")
                break

            
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

            
            results = pose.process(image_rgb)

            # Draw the pose landmarks
            if results.pose_landmarks:
                
                landmarks = results.pose_landmarks.landmark
                ankle = landmarks[mp_pose.PoseLandmark.LEFT_ANKLE]
                knee = landmarks[mp_pose.PoseLandmark.LEFT_KNEE]

                # Calculate angles
                angle_x = math.degrees(math.atan2(knee.y - ankle.y, knee.x - ankle.x))
                angle_y = math.degrees(math.atan2(knee.z - ankle.z, knee.y - ankle.y))

                # Store theta x and theta y values
                theta_x_values.append(angle_x)
                theta_y_values.append(angle_y)

                # Calculate rotation matrix
                rotation_matrix = calculate_rotation_matrix(angle_x, angle_y)

                # Get quaternion from rotation matrix
                r = R.from_matrix(rotation_matrix)
                quaternion = r.as_quat()

                # Store quaternion values
                quaternion_values.append(quaternion)

                # Store timestamp
                timestamps.append(cap.get(cv2.CAP_PROP_POS_MSEC))

        cap.release()

# Plotting
plt.figure(figsize=(10, 8))

# Plot theta x
plt.subplot(3, 1, 1)
plt.plot(timestamps, theta_x_values, label='Theta_x')
plt.xlabel('Time (ms)')
plt.ylabel('Theta_x (degrees)')
plt.legend()

# Plot theta y
plt.subplot(3, 1, 2)
plt.plot(timestamps, theta_y_values, label='Theta_y')
plt.xlabel('Time (ms)')
plt.ylabel('Theta_y (degrees)')
plt.legend()

# Plot quaternion components
quaternion_values = np.array(quaternion_values)
plt.subplot(3, 1, 3)
for i in range(4):
    plt.plot(timestamps, quaternion_values[:, i], label=f'Quaternion_{i}')
plt.xlabel('Time (ms)')
plt.ylabel('Quaternion Component')
plt.legend()

plt.tight_layout()
plt.show()
