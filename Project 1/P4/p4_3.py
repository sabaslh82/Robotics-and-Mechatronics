import cv2
import mediapipe as mp
import numpy as np
import math
from scipy.spatial.transform import Rotation as R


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


with mp_pose.Pose(
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5) as pose:

    # frontal view video (for θx)
    frontal_cap = cv2.VideoCapture(VIDEO_FILES[0])
    while frontal_cap.isOpened():
        success, image = frontal_cap.read()
        if not success:
            print("End of frontal view video.")
            break

        
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        
        results = pose.process(image_rgb)

        # Draw the pose landmarks
        if results.pose_landmarks:
    
            annotated_image = image.copy()
            mp_drawing.draw_landmarks(
                annotated_image,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS,
                landmark_drawing_spec=mp_drawing.DrawingSpec(color=(255, 255, 255), thickness=2, circle_radius=2),
                connection_drawing_spec=mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2))

            # Extract landmark positions for leg
            landmarks = results.pose_landmarks.landmark
            ankle = landmarks[mp_pose.PoseLandmark.LEFT_ANKLE]
            knee = landmarks[mp_pose.PoseLandmark.LEFT_KNEE]

            # Calculate θx
            angle_x = math.degrees(math.atan2(knee.y - ankle.y, knee.x - ankle.x))

            
            

        
        cv2.imshow('Frontal View', annotated_image)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    frontal_cap.release()
    cv2.destroyAllWindows()

    #lateral view video (for θy)
    lateral_cap = cv2.VideoCapture(VIDEO_FILES[1])
    while lateral_cap.isOpened():
        success, image = lateral_cap.read()
        if not success:
            print("End of lateral view video.")
            break

    
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        
        results = pose.process(image_rgb)

        # Draw the pose landmarks
        if results.pose_landmarks:
            
            annotated_image = image.copy()
            mp_drawing.draw_landmarks(
                annotated_image,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS,
                landmark_drawing_spec=mp_drawing.DrawingSpec(color=(255, 255, 255), thickness=2, circle_radius=2),
                connection_drawing_spec=mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2))

            # Extract landmark positions for leg
            landmarks = results.pose_landmarks.landmark
            ankle = landmarks[mp_pose.PoseLandmark.LEFT_ANKLE]
            knee = landmarks[mp_pose.PoseLandmark.LEFT_KNEE]

            # Calculate θy
            angle_y = math.degrees(math.atan2(knee.z - ankle.z, knee.y - ankle.y))

            
           

            # Calculate rotation matrix
            rotation_matrix = calculate_rotation_matrix(angle_x, angle_y)


            
            # Get quaternion from rotation matrix
            r = R.from_matrix(rotation_matrix)
            quaternion = r.as_quat()


            # Extract vector e from quaternion
            e = quaternion[1:]

                
            print("Frame:")
            print("Vector e:", e)
            print("Quaternion:", quaternion)

            

        
        cv2.imshow('Lateral View', annotated_image)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    lateral_cap.release()
    cv2.destroyAllWindows()