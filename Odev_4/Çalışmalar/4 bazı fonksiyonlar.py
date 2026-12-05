import cv2
import numpy as np

kernel=np.ones((5,5),np.uint8) 
print(kernel)

path="mercedes.jpg"
img =cv2.imread(path)
imgGray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY) #griye çevirme
imgBugu=cv2.GaussianBlur(img,(5,5),5) #bulurlama
imgCanny=cv2.Canny(img,100,100)       #Siyah çizdirme
imgGen=cv2.dilate(imgCanny,kernel,4) #genişletme
imgDar=cv2.erode(imgGen,kernel,1)      #daraltma

cv2.imshow("Original",img)
cv2.imshow("gray",imgGray)
cv2.imshow("bugulu",imgBugu)
cv2.imshow("canny",imgCanny)
cv2.imshow("Gen",imgGen)
cv2.imshow("Dar",imgDar)






cv2.waitKey(0)
cv2.destroyAllWindows()
