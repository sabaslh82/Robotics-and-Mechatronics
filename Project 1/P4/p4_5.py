import cv2
import mediapipe as mp
import numpy as np
import math
from scipy.spatial.transform import Rotation as R
import csv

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

# Save data 
with open('pose_data.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Timestamp', 'Theta_x', 'Theta_y', 'Quaternion_0', 'Quaternion_1', 'Quaternion_2', 'Quaternion_3'])
    for timestamp, theta_x, theta_y, quaternion in zip(timestamps, theta_x_values, theta_y_values, quaternion_values):
        writer.writerow([timestamp, theta_x, theta_y, quaternion[0], quaternion[1], quaternion[2], quaternion[3]])
