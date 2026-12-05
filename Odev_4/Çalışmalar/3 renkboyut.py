import cv2

resim= cv2.imread("mercedes.jpg")

print(resim.item(1,1,0))  
print(resim.item(1,1,1))  #ilk değer y ikinci değer x eksenidir. 3.cü değer ise rengi belirtir.
print(resim.item(1,1,2))

cv2.imshow("cerceve",resim)

cv2.waitKey(0)
cv2.destroyAllWindows()
