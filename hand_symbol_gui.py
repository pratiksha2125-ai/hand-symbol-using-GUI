import cv2
import numpy as np
import math
from collections import deque

cap = cv2.VideoCapture(0)
history = deque(maxlen=7)

# ---------------- Finger Detection ----------------
def detect_fingers(contour):
    hull = cv2.convexHull(contour, returnPoints=False)
    if hull is None or len(hull) < 3:
        return 0

    defects = cv2.convexityDefects(contour, hull)
    if defects is None:
        return 0

    gaps = 0
    for i in range(defects.shape[0]):
        s, e, f, d = defects[i][0]

        start = contour[s][0]
        end = contour[e][0]
        far = contour[f][0]

        a = np.linalg.norm(end - start)
        b = np.linalg.norm(far - start)
        c = np.linalg.norm(end - far)

        angle = math.acos((b*b + c*c - a*a) / (2*b*c + 1e-5))

        if angle < math.pi / 2 and d > 10000:
            gaps += 1

    return min(5, gaps + 1)

# ---------------- Main Loop ----------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    # Region of Interest
    roi = frame[100:420, 100:420]

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    lower_skin = np.array([0, 20, 70], dtype=np.uint8)
    upper_skin = np.array([20, 255, 255], dtype=np.uint8)

    mask = cv2.inRange(hsv, lower_skin, upper_skin)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)

    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    symbol = "No Hand"
    confidence = 0

    if contours:
        contour = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(contour)

        if area > 6000:
            fingers = detect_fingers(contour)
            history.append(fingers)

            stable = max(set(history), key=history.count)

            symbols = {
                0: ("✊ Fist", 85),
                1: ("☝️ Pointing", 88),
                2: ("✌️ Victory", 90),
                3: ("Three Fingers", 92),
                4: ("Four Fingers", 94),
                5: ("✋ Open Palm", 96)
            }

            if stable in symbols:
                symbol, confidence = symbols[stable]

    # Draw only ROI box (no contour)
    cv2.rectangle(frame, (100, 100), (420, 420), (255, 0, 0), 2)

    cv2.putText(frame, f"Symbol: {symbol}",
                (10, 40), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2)

    cv2.putText(frame, f"Confidence: {confidence}%",
                (10, 80), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2)

    cv2.imshow("Hand Symbol Recognition", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
