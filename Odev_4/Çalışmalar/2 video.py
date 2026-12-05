import cv2

frameWidtth= 640
framHeight= 360

cap=cv2.VideoCapture(0)  #kamerayı çalıştırır , eğer 0 yerine video ismi yazılırsa onu oynatır.

while True:
    succsess,img = cap.read()  #kameradaki görüntüyü alır
    img=cv2.resize(img,(frameWidth ,framHeight)) #yukarıdaki frame bilgilerine göre videoyu boyutunu düzenler.
    cv2.imshow("video1",img)   #kameradaki görüntüyü gösterir

    if cv2.waitKey(25) & 0XFF ==ord("q"):  #q ya basıldığında kamera kapanır.
        break

cap.release()
cv2.destroyAllWindows()
