import time
import cv2

class FPSCounter:
    def __init__(self):
        self.prev_time = 0

    def draw_fps(self, img):
        curr_time = time.time()
        fps = 1 / (curr_time - self.prev_time) if self.prev_time != 0 else 0
        self.prev_time = curr_time
        cv2.putText(img, f'FPS: {int(fps)}', (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        return img
