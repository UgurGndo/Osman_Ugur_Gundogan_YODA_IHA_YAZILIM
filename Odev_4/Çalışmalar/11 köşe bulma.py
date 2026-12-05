import cv2
import numpy as np

img = cv2.imread("tahta.jpg")
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #2li kanala çevirmeden griye çevirme
img_gray = np.float32(img_gray) #floata çevirme

koseler = cv2.goodFeaturesToTrack(img_gray, 70, 0.001, 10) #köşe noktaları belirleme

koseler = np.int32(koseler) #floattan tekrar inte çevirme

for kose in koseler:
    x, y = kose.ravel()
    cv2.circle(img, (x, y), 5, (0, 255, 0), -1)  #her köşeye bir daire çizme

cv2.imshow("resim", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
