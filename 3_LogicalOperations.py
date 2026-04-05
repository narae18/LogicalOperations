import cv2
import numpy as np
import os

img = cv2.imread("images.png", 0)  # grayscale

os.makedirs("results/logical", exist_ok=True)

# 이진화 (중요!!)
_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# 자기 자신과 연산
img2 = binary.copy()

# AND
and_op = cv2.bitwise_and(binary, img2)

# OR
or_op = cv2.bitwise_or(binary, img2)

# NOT
not_op = cv2.bitwise_not(binary)


cv2.imwrite("results/logical/and.png", and_op)
cv2.imwrite("results/logical/or.png", or_op)
cv2.imwrite("results/logical/not.png", not_op)
print("Logical operations complete, CHECK results/logical/  ")
