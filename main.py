import cv2
import numpy as np
from hand_tracking import HandDetector

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

detector = HandDetector()
canvas = np.zeros((720, 1280, 3), np.uint8)

drawColor = (255, 0, 255)
brushThickness = 10
xp, yp = 0, 0

colors = [(255, 0, 255), (255, 0, 0), (0, 255, 0), (0, 0, 255)]
colorIndex = 0

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    img = detector.findHands(img)
    lmList = detector.findPosition(img)

    if len(lmList) != 0:
        x1, y1 = lmList[8][1:]   # Index finger
        x2, y2 = lmList[12][1:]  # Middle finger

        fingers = detector.fingersUp(lmList)

        # ✊ Clear Screen (Fist)
        if fingers.count(True) == 0:
            canvas = np.zeros((720, 1280, 3), np.uint8)
            xp, yp = 0, 0

        # 🤚 Change Color (All fingers)
        elif fingers.count(True) == 5:
            colorIndex = (colorIndex + 1) % len(colors)
            drawColor = colors[colorIndex]
            xp, yp = 0, 0

        # ✌️ Pause (Index + Middle)
        elif fingers[1] and fingers[2]:
            xp, yp = 0, 0

        # ☝️ Draw (Index only)
        elif fingers[1] and not fingers[2]:
            if xp == 0 and yp == 0:
                xp, yp = x1, y1

            cv2.line(canvas, (xp, yp), (x1, y1), drawColor, brushThickness)
            xp, yp = x1, y1

        cv2.circle(img, (x1, y1), 8, drawColor, cv2.FILLED)

    # Merge canvas and webcam
    imgGray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, imgInv = cv2.threshold(imgGray, 50, 255, cv2.THRESH_BINARY_INV)
    imgInv = cv2.cvtColor(imgInv, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, imgInv)
    img = cv2.bitwise_or(img, canvas)

    cv2.imshow("Virtual Air Drawing", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
