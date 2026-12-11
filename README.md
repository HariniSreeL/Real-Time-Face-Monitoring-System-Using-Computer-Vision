# AI-Based Examination Proctoring System – Face Monitoring Prototype

## Project scope
This is an individual, standalone Python prototype inspired by the face-presence monitoring concept used in online examination proctoring. It detects faces from a webcam feed, displays the number of detected faces, shows a status message, and records status events in a CSV file.

## Features
- Webcam capture using OpenCV
- Face detection using the pre-trained Haar Cascade frontal-face classifier distributed with OpenCV
- No-face, one-face and multiple-face status messages
- Face-count display and bounding boxes
- Timestamped CSV event log

## Requirements
- Python 3.9 or later
- A working webcam
- Windows, macOS or Linux
- Internet connection for the first-time package installation

## Setup (Windows PowerShell)
1. Extract the ZIP file.
2. Open the extracted `AI_Exam_Proctoring_Project` folder in VS Code.
3. Open Terminal and create a virtual environment:

   `py -m venv .venv`

4. Activate it:

   `.venv\\Scripts\\Activate.ps1`

   If PowerShell blocks activation, use Command Prompt and run:
   `.venv\\Scripts\\activate.bat`

5. Install the dependency:

   `python -m pip install -r requirements.txt`

6. Run:

   `python main.py`

7. Allow camera access if Windows asks.
8. Press `Q` or `ESC` in the camera window to stop.

## Output
A timestamped CSV file is created inside `logs/`. It records the time, event label and face count. The `screenshots/` folder is reserved for screenshots you capture during your own test.

## How it works
1. OpenCV opens the default webcam (camera index 0).
2. Each captured frame is mirrored and converted to grayscale.
3. The Haar Cascade classifier searches for frontal-face patterns.
4. Rectangles are drawn around detected faces.
5. The application displays the face count and status.
6. Status changes and periodic status updates are written to a CSV file.

## Limitations
- Haar Cascade detects face-like patterns; it does not identify a person's identity.
- Detection accuracy depends on lighting, camera quality, face angle and occlusion.
- Looking-away detection, gaze estimation, identity verification, screen monitoring and cheating detection are not implemented.
- The application does not prove that misconduct has occurred. Alerts are only events for human review.
- This is an educational prototype and must not be used as the sole basis for disciplinary decisions.

## Suggested tests
- One person facing the camera
- Empty camera view
- Two people visible
- Different lighting conditions
- Partial face visibility

Record actual results in your report; do not invent accuracy figures.
