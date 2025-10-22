import cv2
import numpy as np

def cartoonvid():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Cannot open webcam")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        frame_small = cv2.pyrDown(frame)
        num_iter = 5 
        for _ in range(num_iter):
            frame_small = cv2.bilateralFilter(frame_small, d=9, sigmaColor=9, sigmaSpace=7)
        cartoon_frame = cv2.pyrUp(frame_small)

        hsv = cv2.cvtColor(cartoon_frame, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[...,1] = np.clip(hsv[...,1] * 1.3, 0, 255)
        hsv[...,2] = np.clip(hsv[...,2] * 1.3, 0, 255)
        cartoon_frame = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
 
        gray = cv2.cvtColor(cartoon_frame, cv2.COLOR_BGR2GRAY)
        gray_blur = cv2.medianBlur(gray, 7)
        img_edge = cv2.adaptiveThreshold(gray_blur, 255,
                                         cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                         cv2.THRESH_BINARY, 7, 2)
        edges_bgr = cv2.cvtColor(img_edge, cv2.COLOR_GRAY2BGR)


        cartoon_effect = cv2.bitwise_and(cartoon_frame, edges_bgr)

        cv2.imshow("Original Video", frame)
        cv2.imshow("Ghibli-style Cartoon Video", cartoon_effect)
        
        if (cv2.waitKey(1) & 0xFF == ord('q') or 
            cv2.getWindowProperty("Ghibli-style Cartoon Video", cv2.WND_PROP_VISIBLE) < 1):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    cartoonvid()
