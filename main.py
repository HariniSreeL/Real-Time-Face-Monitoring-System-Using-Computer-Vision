"""
AI-Based Examination Proctoring System
Standalone educational prototype: webcam face-presence monitoring.

Features:
- Live webcam feed
- Face detection using OpenCV Haar Cascade
- No-face and multiple-face status alerts
- Event logging with timestamps
- CSV session summary

This is a prototype, not a production-grade proctoring or identity-verification system.
"""

import csv
import time
from datetime import datetime
from pathlib import Path

import cv2

from event_logger import EventLogger

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"


def main():
    cascade = cv2.CascadeClassifier(CASCADE_PATH)
    if cascade.empty():
        raise RuntimeError("Could not load OpenCV Haar Cascade model.")

    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError(
            "Webcam could not be opened. Close other camera apps and check permissions."
        )

    logger = EventLogger(LOG_DIR)
    last_status = None
    last_log_time = 0.0
    log_interval = 3.0
    print("Camera started. Press Q or ESC in the camera window to quit.")

    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("Unable to read a frame from the webcam.")
                break

            # Mirror the preview to make it feel like a normal webcam.
            frame = cv2.flip(frame, 1)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            faces = cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(50, 50)
            )

            face_count = len(faces)
            if face_count == 0:
                status = "NO FACE DETECTED"
                colour = (0, 0, 255)
            elif face_count == 1:
                status = "ONE FACE DETECTED"
                colour = (0, 180, 0)
            else:
                status = "MULTIPLE FACES DETECTED"
                colour = (0, 165, 255)

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), colour, 2)
                cv2.putText(
                    frame, "Face", (x, max(25, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, colour, 2
                )

            now = time.time()
            # Log when status changes, and periodically while a status persists.
            if status != last_status or now - last_log_time >= log_interval:
                logger.log(status, face_count)
                last_status = status
                last_log_time = now

            cv2.putText(
                frame, f"Faces: {face_count}", (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2
            )
            cv2.putText(
                frame, status, (15, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, colour, 2
            )
            cv2.putText(
                frame, "Press Q or ESC to exit", (15, frame.shape[0] - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1
            )

            cv2.imshow("AI Exam Proctoring - Face Monitoring Prototype", frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break

    finally:
        camera.release()
        cv2.destroyAllWindows()
        logger.close()
        print(f"Session log saved in: {LOG_DIR}")
        print("Camera closed.")


if __name__ == "__main__":
    main()
