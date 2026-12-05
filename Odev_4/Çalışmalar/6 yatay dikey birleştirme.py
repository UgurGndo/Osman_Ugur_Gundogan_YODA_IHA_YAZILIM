import cv2
import numpy as np

img1 = cv2.imread("mercedes.jpg")
img2 = cv2.imread("a_gri.jpg")

print(img1.shape)
print(img2.shape)

img1 = cv2.resize(img1, (0, 0), None, 0.5, 0.5)
img2 = cv2.resize(img2, (0, 0), None, 0.5, 0.5)

img1 = cv2.cvtColor(img1, cv2.COLOR_GRAY2BGR) #gri olduğu için 

yatay = np.hstack((img1, img2))   #yatay birleştirme
dikey = np.vstack((img1, img2))   #dikey birleştirme

cv2.imshow('Dikey', dikey)
cv2.imshow('Yatay', yatay)

cv2.waitKey(0)
cv2.destroyAllWindows()

