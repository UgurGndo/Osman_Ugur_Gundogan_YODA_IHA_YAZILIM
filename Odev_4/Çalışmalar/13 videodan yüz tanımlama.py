import cv2
import numpy as np

cam = cv2.VideoCapture(0) #kamerayı çalıştırma

while True:
    x, cap = cam.read()

    face_casc = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
    eye_casc = cv2.CascadeClassifier("haarcascade_eye.xml")                 #xml dosyalarnı belirleme
    smile_casc = cv2.CascadeClassifier("haarcascade_smile.xml")

    gray = cv2.cvtColor(cap, cv2.COLOR_BGR2GRAY)      #2li kanala çevirmeden griye çevirme

    faces = face_casc.detectMultiScale(gray, 1.1, 4)
    #eyes = eye_casc.detectMultiScale(gray, 1.1, 4)       #yüz göz ve ağızı algılama
    #smiles = smile_casc.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in faces:
        cv2.rectangle(cap, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(cap, 'face', (x+w-60, y+h+17), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 0, 0), 2) #yüzü çerceve içine alma

    #for (a, b, c, d) in eyes:
         #cv2.rectangle(cap, (a, b), (a+c, b+d), (255, 0, 0), 1)
         #cv2.putText(cap, 'eye', (a+c-60, b+d+17), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 0, 0), 1) #gözleri çerceve içine alma

    #for (k, l, m, n) in smiles:
        #cv2.rectangle(cap, (k, l), (k+m, l+n), (255, 0, 0), 1)
        #cv2.putText(cap, 'smile', (k+m-60, l+n+17), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 1)  #ağızı çerceve içine alma

    cv2.imshow("goruntu", cap)

    if cv2.waitKey(1) & 0xff == ord("q"):  #videoyu kapama
        break

cam.release()
cv2.destroyAllWindows()
