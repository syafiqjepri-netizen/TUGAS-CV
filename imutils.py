import numpy as np
import cv2

def translate(image, x, y):
    M = np.float32([[1, 0, x], [0, 1, y]])
    shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
    return shifted

# --- Bagian utama program ---
image = cv2.imread("foto1.jpg")  # ganti dengan nama file gambarmu
cv2.imshow("Original", image)

shifted = translate(image, 50, 30)  # geser kanan 50, bawah 30 piksel
cv2.imshow("Shifted Image", shifted)

cv2.waitKey(0)
cv2.destroyAllWindows()
