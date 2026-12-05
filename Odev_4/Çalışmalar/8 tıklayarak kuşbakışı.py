import cv2
import numpy as np

circles=np.zeros((4,2),np.int32)  #daire oluşturma
counter=0

def mousePoints(event, x, y, flags, param):
    global counter
    if event == cv2.EVENT_LBUTTONDOWN:           #bu fonksiyon yardımıyla fare ile sol tık yaptığımız yerlere
        circles[counter] = x, y                   #nokta koyacağımız yerleri seçiyoruz
        counter = counter + 1
        print(circles)

cv2.namedWindow("myImage", cv2.WINDOW_NORMAL)
img = cv2.imread("mercedes.jpg")

while True:
    if counter == 4:
        width, height = 120, 140
        pts1 = np.float32([circles[0], circles[1], circles[2], circles[3]])
        pts2 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])     #seçtiğimiz şekildeki yeri kuşbakışı olarak çeviriyoruz
        matrix = cv2.getPerspectiveTransform(pts1, pts2)
        output = cv2.warpPerspective(img, matrix, (width, height))
        cv2.imshow("Kusbakisi", output)

    for x in range(0, 4):
        cv2.circle(img, (circles[x][0], circles[x][1]), 5, (255, 0, 0), cv2.FILLED)     #nokta koymayı seçtiğimiz yerlere nokta koyuyoruz

    cv2.imshow("myImage", img)
    cv2.setMouseCallback("myImage", mousePoints)
    cv2.waitKey(1)
