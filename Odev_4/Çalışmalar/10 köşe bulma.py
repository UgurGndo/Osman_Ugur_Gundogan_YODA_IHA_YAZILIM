import cv2
import numpy as np

img = cv2.imread("mercedes.jpg")

laplacian = cv2.Laplacian(img, cv2.CV_64F)

sobel = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=5)  #dikey olarak çizgiler atıp farklı yerleri köşe olarak belirler
sobely = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=5) #yatay olarak çizgiler atıp farklı yerleri köşe olarak belirler

cv2.imshow("orijinal", img)
cv2.imshow("sobel dikey", sobel)
cv2.imshow("sobel yatay", sobely)
