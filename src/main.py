
import cv2
import numpy as np
import time
from PIL import Image
from util import get_yellow_limits

# Initialize webcam (default camera index = 0)
cap = cv2.VideoCapture(0)

# Initialize FPS variables
prev_time = 0
fps = 0

while True:
    # Capture frame from webcam
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Apply yellow color threshold
    lower, upper = get_yellow_limits()
    mask = cv2.inRange(hsv, lower, upper)

    # Morphological operations to reduce noise and close gaps
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    # Copy original frame for drawing
    frame_with_boxes = frame.copy()

    # Find bounding box of detected yellow region
    pil_mask = Image.fromarray(mask)
    bbox = pil_mask.getbbox()  # (x0, y0, x1, y1) or None

    if bbox:
        x0, y0, x1, y1 = bbox
        cv2.rectangle(frame_with_boxes, (x0, y0), (x1, y1), (0, 255, 0), 5)

    # --- FPS calculation ---
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if (curr_time - prev_time) > 0 else fps
    prev_time = curr_time

    # FPS text formatting
    fps_text = f"FPS: {fps:.1f}"
    if fps > 15:
        fps_color = (0, 255, 0)      # Green = good
    elif fps > 10:
        fps_color = (0, 255, 255)    # Yellow = warning
    else:
        fps_color = (0, 0, 255)      # Red = low

    cv2.putText(
        frame_with_boxes,
        fps_text,
        (frame_with_boxes.shape[1] - 150, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        fps_color,
        2,
        cv2.LINE_AA,
    )

    # Display output
    cv2.imshow("Yellow Detection", frame_with_boxes)

    # Exit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
