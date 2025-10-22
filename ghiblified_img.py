import cv2
import numpy as np
import easygui

def resize_image(image, target_width=800):
    """Resize image while maintaining aspect ratio"""
    height, width = image.shape[:2]
    aspect_ratio = height / width
    target_height = int(target_width * aspect_ratio)
    return cv2.resize(image, (target_width, target_height))

def refined_cartoon():
    image_path = easygui.fileopenbox(title="Select an Image for Cartoon Effect")
    if image_path is None:
        print("No file selected.")
        return

    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        print("Error loading image. Check the file path.")
        return

    img_color = img_bgr.copy()
    for _ in range(7):
        img_color = cv2.bilateralFilter(img_color, 9, 9, 7)

    img_gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    img_blur = cv2.medianBlur(img_gray, 7)
    img_edge = cv2.adaptiveThreshold(img_blur, 255,
                                    cv2.ADAPTIVE_THRESH_MEAN_C,
                                    cv2.THRESH_BINARY,
                                    9, 2)
    img_edge = cv2.cvtColor(img_edge, cv2.COLOR_GRAY2BGR)
    cartoon = cv2.bitwise_and(img_color, img_edge)

    # Color adjustments
    cartoon_hsv = cv2.cvtColor(cartoon, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(cartoon_hsv)
    h = cv2.add(h, 5)
    s = cv2.multiply(s, 1.2)
    v = cv2.multiply(v, 1.1)
    cartoon_ghibli = cv2.cvtColor(cv2.merge([h, s, v]), cv2.COLOR_HSV2BGR)

    display_original = resize_image(img_bgr)
    display_cartoon = resize_image(cartoon_ghibli)

    cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
    cv2.namedWindow("Ghibli-Inspired Cartoon", cv2.WINDOW_NORMAL)
    
    # Set initial window sizes
    cv2.resizeWindow("Original Image", display_original.shape[1], display_original.shape[0])
    cv2.resizeWindow("Ghibli-Inspired Cartoon", display_cartoon.shape[1], display_cartoon.shape[0])

    cv2.imshow("Original Image", display_original)
    cv2.imshow("Ghibli-Inspired Cartoon", display_cartoon)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    refined_cartoon()