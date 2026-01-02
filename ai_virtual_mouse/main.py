import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import time

from hand_tracking import HandDetector
from gesture_control import fingers_up, distance
from utils import FPSCounter

# Setup
wCam, hCam = 640, 480
frameR = 100
smoothening = 7
plocX, plocY = 0, 0
clocX, clocY = 0, 0
screen_w, screen_h = pyautogui.size()

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)
detector = HandDetector()
fps_counter = FPSCounter()

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    img = detector.find_hands(img)
    lm_list = detector.get_position(img)

    if lm_list:
        x1, y1 = lm_list[8][1], lm_list[8][2]
        x2, y2 = lm_list[12][1], lm_list[12][2]
        fingers = fingers_up(lm_list)

        if fingers[1] == 1 and fingers[2] == 0:
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, screen_w))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, screen_h))
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening
            pyautogui.moveTo(screen_w - clocX, clocY)
            plocX, plocY = clocX, clocY
            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)

        if fingers[1] == 1 and fingers[2] == 1:
            length = distance(lm_list[8], lm_list[12])
            if length < 40:
                pyautogui.click()
                cv2.circle(img, (x1, y1), 15, (0, 255, 0), cv2.FILLED)

    img = fps_counter.draw_fps(img)
    cv2.imshow("AI Virtual Mouse", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
