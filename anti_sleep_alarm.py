import cv2
import pygame
import time

# Initialize pygame mixer
pygame.mixer.init()

# Load MP3 song
pygame.mixer.music.load("song.mp3")

# Load Haar Cascade for eye detection
eye_cascade = cv2.CascadeClassifier("haarcascade_eye.xml")

# Start webcam
cap = cv2.VideoCapture(0)

# Variables
closed_frames = 0
threshold = 20

# FPS calculation
prev_time = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    eyes = eye_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Eyes detected
    if len(eyes) > 0:

        closed_frames = 0
        status = "AWAKE"
        color = (0, 255, 0)

        # Stop song if playing
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.stop()

        # Draw rectangles around eyes
        for (x, y, w, h) in eyes:
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (255, 0, 0),
                2
            )

    else:

        closed_frames += 1
        status = "DROWSY"
        color = (0, 0, 255)

        # Play song after threshold
        if closed_frames > threshold:
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.play()

    # FPS Calculation
    current_time = time.time()

    if current_time - prev_time > 0:
        fps = 1 / (current_time - prev_time)
    else:
        fps = 0

    prev_time = current_time

    # Status Display
    cv2.putText(
        frame,
        f"Status: {status}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    # FPS Display
    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 0),
        2
    )

    # Closed Frames Display
    cv2.putText(
        frame,
        f"Closed Frames: {closed_frames}",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 255),
        2
    )

    cv2.imshow("Anti Sleep Alarm System", frame)

    # Press ESC to exit
    key = cv2.waitKey(1)
    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()