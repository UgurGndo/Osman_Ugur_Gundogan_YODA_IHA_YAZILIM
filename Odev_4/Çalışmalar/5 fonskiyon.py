import cv2

path="mercedes.jpg"

Width=400
Height=400

img=cv2.imread(path)
print(img.shape)

imgRes=cv2.resize(img,(Width,Height))  #boyutu değiştirme
imgCrop=img[200:450,0:690]        #kırpma
imgCropRes=cv2.resize(imgCrop,(img.shape[1],img.shape[0])) #kırpılanı tekrar eski boyuta getirme



cv2.imshow("normal",img)
cv2.imshow("resize",imgRes)
cv2.imshow("crop",imgCrop)
cv2.imshow("cropresize",imgCropRes)




cv2.waitKey()
cv2.destroyAllWindows()
