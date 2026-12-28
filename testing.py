import cv2

img = cv2.imread('senor-pink-foto-3072856004.jpg', -1)
img = cv2.resize(img, (0,0), fx = 2, fy = 2)
img = cv2.flip(img,cv2.ROTATE_180)
cv2.imshow('Senor black', img)
cv2.waitKey(5000)
cv2.destroyAllWindows()