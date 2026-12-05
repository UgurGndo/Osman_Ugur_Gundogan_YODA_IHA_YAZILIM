import cv2
import numpy as np

img = cv2.imread("")  #bende bakılacak foto olmadığı için boş random sayılar
width, height = 120, 140 #kuşbakışı fotonun boyutu
pts1 = np.float32([[907, 716], [967, 653], [1078, 753], [1129, 687]]) #kuşbakışı bakılacak yerin noktaları
pts2 = np.float32([[0, 0], [width, 0], [0, height], [width, height]]) #kuşbakışı fotonun köşeleri
matrix = cv2.getPerspectiveTransform(pts1, pts2) #matrixe çvirme
output = cv2.warpPerspective(img, matrix, (width, height)) #kuşbakışı fotoyu oluşturma 
print(pts1)

for x in range(0, 4):
    cv2.circle(img, (pts1[x][0], pts1[x][1]), 5, (255, 0, 0), cv2.FILLED) #bakılacak yerin her köşesine daire koyma 

cv2.imshow("Resim", img)
cv2.imshow("Kus bakisi", output)
cv2.waitKey(0)
