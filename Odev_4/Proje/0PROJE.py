import cv2 
import time  


yuz_modeli = cv2.CascadeClassifier("haarcascade_frontalface_default.xml") #yüz tanımlayan hazır xml dosyası


kamera = cv2.VideoCapture(0) #kamerayı çalıştıran fonksiyon

merkezler = []  # Son 60 merkez noktasını tutan liste
baslangic_zamani = 0  # Yüzün ilk tespit edildiği anı tutan değişken
gecen_sure = 0  # Yüzün ekranda kaldığı toplam süreyi tutan değişken

while True:
    
    _, kare = kamera.read() #anlık kamerayı alır

    gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY) #program daha hızlı çalışması için griye çevviren fonksiyon
    yuzler = yuz_modeli.detectMultiScale(gri, 1.1, 4) #yüzü tespit eden fonksiyon

    if len(yuzler) > 0:
        
        x, y, genislik, yukseklik = yuzler[0] # Tespit edilen ilk yüzün konum ve boyutunu alan fonksiyon 

        cv2.rectangle(kare, (x, y), (x + genislik, y + yukseklik), (0, 255, 0), 2) #yüzün etrafına çerceveyi çizen fonksiyon

       
        merkez_x = x + genislik // 2
        merkez_y = y + yukseklik // 2             # Dikdörtgenin merkez koordinatlarını hesaplayan fonksiyon
        merkezler.append((merkez_x, merkez_y))

        
        if len(merkezler) > 60: 
            merkezler.pop(0) # Liste 60 noktayı aşarsa listeyi değiştiren fonksiyon

        
        if baslangic_zamani == 0:
            baslangic_zamani = time.time() #Zamanı başlatan fonksiyon

        
        gecen_sure = time.time() - baslangic_zamani #Geçen süreyi tutan değişken

        
        cv2.putText(kare, f"Merkez: ({merkez_x}, {merkez_y})", (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)# Merkez koordinatlarını ekranın yazdıran fonksiyon
    else:
        
        baslangic_zamani = 0 #Yüz kameradan gidince sayacı sıfırlayan fonksiyon
        gecen_sure = 0

    
    for i in range(1, len(merkezler)):
        cv2.line(kare, merkezler[i - 1], merkezler[i], (255, 0, 0), 2) #Kaydedilen son 60 merkez noktasını çizen fonksiyon

    
    cv2.putText(kare, f"Sure: {gecen_sure:.1f} sn", (kare.shape[1] - 180, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)# Geçen süreyi ekranın sağ üst köşesine yazan fonksiyon

    
    cv2.imshow("Yuz Takibi", kare) 
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


kamera.release()
cv2.destroyAllWindows()
