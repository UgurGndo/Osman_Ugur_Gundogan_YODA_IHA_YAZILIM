import cv2
import numpy as np

face_casc = cv2.CascadeClassifier("haarcascade_frontalface_default.xml") #önceden var olan yüz tanıyan xml dosyası

img = cv2.imread("galata.jpg")

griton = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #2li kanala düşürmeden griye çevirme

faces = face_casc.detectMultiScale(griton, 2, 2)  #yüzleri algılama 

print(faces)

for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2) #yüzleri dikdörtgene alma

cv2.imshow("face", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
