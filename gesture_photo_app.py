
import cv2
import mediapipe as mp
import numpy as np
import os
import time
import math

os.makedirs("captured_photos", exist_ok=True)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Webcam not detected")
    exit()

current_filter = "Normal"
last_action_time = 0
cooldown = 1.0
photo_count = 0

def apply_filter(image, filter_name):
    if filter_name == "Grayscale":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    elif filter_name == "Sepia":
        kernel = np.array([
            [0.272, 0.534, 0.131],
            [0.349, 0.686, 0.168],
            [0.393, 0.769, 0.189]
        ])
        return cv2.transform(image, kernel)

    elif filter_name == "Negative":
        return cv2.bitwise_not(image)

    elif filter_name == "Blur":
        return cv2.GaussianBlur(image, (21, 21), 0)

    return image

def distance(point1, point2):
    return math.sqrt(
        (point1.x - point2.x) ** 2 +
        (point1.y - point2.y) ** 2
    )

print("Gesture-Controlled Photo App Started!")
print("Press Q to exit.")

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    gesture_text = "Show your hand"

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = hand_landmarks.landmark

            thumb_tip = landmarks[4]
            index_tip = landmarks[8]
            middle_tip = landmarks[12]
            ring_tip = landmarks[16]
            pinky_tip = landmarks[20]

            index_distance = distance(thumb_tip, index_tip)
            middle_distance = distance(thumb_tip, middle_tip)
            ring_distance = distance(thumb_tip, ring_tip)
            pinky_distance = distance(thumb_tip, pinky_tip)

            index_touch = index_distance < 0.05
            middle_touch = middle_distance < 0.05
            ring_touch = ring_distance < 0.05
            pinky_touch = pinky_distance < 0.05

            current_time = time.time()

            if current_time - last_action_time > cooldown:

                if index_touch:
                    photo_count += 1

                    photo = apply_filter(
                        frame.copy(), current_filter
                    )

                    filename = f"captured_photos/photo_{photo_count}.jpg"
                    cv2.imwrite(filename, photo)

                    gesture_text = "PHOTO CAPTURED!"
                    print("Photo saved:", filename)

                    last_action_time = current_time

                elif middle_touch:
                    current_filter = "Grayscale"
                    gesture_text = "Grayscale Filter"
                    last_action_time = current_time

                elif ring_touch:
                    current_filter = "Sepia"
                    gesture_text = "Sepia Filter"
                    last_action_time = current_time

                elif pinky_touch:
                    current_filter = "Negative"
                    gesture_text = "Negative Filter"
                    last_action_time = current_time

                else:
                    gesture_text = "Hand Detected"

    filtered_frame = apply_filter(frame, current_filter)

    cv2.putText(
        filtered_frame,
        "GESTURE PHOTO APP",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )

    cv2.putText(
        filtered_frame,
        f"Filter: {current_filter}",
        (20, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.putText(
        filtered_frame,
        gesture_text,
        (20, 115),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2
    )

    cv2.putText(
        filtered_frame,
        f"Photos: {photo_count}",
        (20, 155),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (0, 255, 255),
        2
    )

    cv2.imshow("Gesture-Controlled Photo App", filtered_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
hands.close()
cv2.destroyAllWindows()

print("Gesture Photo App Closed.")
print("Photos saved in captured_photos folder.")
