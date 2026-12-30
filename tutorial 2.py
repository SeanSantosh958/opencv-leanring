import cv2
import random

img = cv2.imread('senor-pink-foto-3072856004.jpg', -1)
tag = img[50:170, 10:120]
img[60:180, 20:130] = tag

for i in range(100):
    for j in range(img.shape[1]):
        img[i][j] = [random.randint(0,255),random.randint(0,255), random.randint(0,255)]
cv2.imshow('Image', img)
cv2.imshow('Copy', tag)
cv2.waitKey(0)
cv2.destroyAllWindows()

