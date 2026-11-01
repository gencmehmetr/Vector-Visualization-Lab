import numpy as np
import matplotlib.pyplot as plt


def orijinal_vektör(vektör):

    x,y = vektör[0, 0],vektör[1, 0]   ## böyle yapmak daha kullanışlı

    limit = max(abs(x), abs(y)) + 2  ## burda limit değişkenine en büyük değerin 2 fazlasını atadık sonra kullancaz

    plt.plot([-limit, limit], [0, 0], color='black')  # X ekseni (x bileşenleri y bileşenleri ve renk)
    plt.plot([0, 0], [-limit, limit], color='black')  # Y ekseni (çizgi çekmek için kullanıyoruz burda)

    plt.quiver(0, 0, x, y, angles='xy', scale_units='xy', scale=1, color='blue', label='Orijinal')
    ## başlangıç noktası , bitiş noktası girdik vektörü çizdik
    ## angles ile başlayıp sxale=1 ile biten kısım standart x ve y nin 1 birim x in 1 birim y ye eşit olması için
    ## label da kenarda adı yazcak

    plt.scatter(x, y, color='red', label='Vektör Ucu') ## bu işaret koymak için

    plt.title("Orijinal Vektör") ## bu başlığı belirlemek için

    plt.xlabel("X Ekseni") ## bu ikisini x ekseni ve y eksenine isim vermek için kullanıyoruz. ÖRN: hız zaman falan için
    plt.ylabel("Y Ekseni")


    plt.grid(True) ## bu ızgaralı görünüm sağlıyor

    plt.legend() ##bu ekranın sağ üst köşesindeki bilgilendirme kutucuğunu sağlar -- label ile isimlendirdiklerimizi ve yanında hangi renk ile göründüğünü falan yazdırıyor

    plt.axis('equal')  ## x ve y oranını eşitliyor 1 birim x = 1 birim y oluyor bu sayede-- equal i değiştirip oranı değiştirebiliriz
    plt.axis([-limit, limit, -limit, limit]) ## ne kadarlık bir alan gösterilecek onu ayarlıyor

    plt.show() ##en son göstermek için ,, bu herşeyi temizler ve vektörü ekrana bastırır


def karşılaştırmalı_vektör(orijinalvektör, yenivektör):

    x1,y1 = orijinalvektör[0, 0],orijinalvektör[1, 0]
    x2,y2 = yenivektör[0, 0],yenivektör[1, 0]

    limit = max(abs(x1), abs(y1), abs(x2), abs(y2)) + 2

    plt.plot([-limit, limit], [0, 0], color='black')
    plt.plot([0, 0], [-limit, limit], color='black')

    plt.quiver(0, 0, x1, y1, angles='xy', scale_units='xy', scale=1, color='blue', label='Orijinal Vektör')
    plt.scatter(x1, y1, color='blue')

    plt.quiver(0, 0, x2, y2, angles='xy', scale_units='xy', scale=1, color='red', label="Yeni Vektör")
    plt.scatter(x2, y2, color='red')

    plt.title("Karşılaştırma Grafiği")

    plt.xlabel("X Ekseni")
    plt.ylabel("Y Ekseni")

    plt.grid(True)
    plt.legend() ## renk-isim bilgisi  ##bilgileri quiver den çekiyor

    plt.axis('equal')
    plt.axis([-limit, limit, -limit, limit])


    plt.savefig("KarşılaştırmaGrafiği", dpi=300, bbox_inches='tight') ## isim,kalite, etrafta boşluk olmasın diye
    ## arka arkaya yapınca eskisini silip yenisini kaydediyor aynı isimli diye galiba

    plt.show()