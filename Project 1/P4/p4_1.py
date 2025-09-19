import cv2
import mediapipe as mp

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose


VIDEO_FILES = ['d:/project1_mechatronic/Taha_frontal.mp4', 'd:/project1_mechatronic/Taha_lateral.mp4']
BG_COLOR = (192, 192, 192) 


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
                mp_drawing.draw_landmarks(
                    image,
                    results.pose_landmarks,
                    mp_pose.POSE_CONNECTIONS,
                    landmark_drawing_spec=mp_drawing.DrawingSpec(color=(255, 255, 255), thickness=2, circle_radius=2),
                    connection_drawing_spec=mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2))

            
            cv2.imshow('Pose Detection', image)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()

cv2.destroyAllWindows()
