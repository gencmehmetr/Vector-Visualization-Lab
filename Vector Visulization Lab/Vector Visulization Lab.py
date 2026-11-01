import numpy as np
import matplotlib.pyplot as plt
from fonksiyonlar3 import *

while True:
    print("\n--Matrix Toolkit--")
    try:
        x = float(input("\nVektörünüzün X bileşenini girin: "))
        y = float(input("Vektörünüzün Y bileşenini girin: "))
    except ValueError:
        print("Hata: Lütfen geçerli bir sayı giriniz!")
        continue
    Vektör = np.array([[x], [y]])

    orijinal_vektör(Vektör)

    print("\nYapmak İstediğiniz İşlemi Seçiniz:")
    print("A- Ölçekleme Dönüşümü")
    print("B- Döndürme Dönüşümü")
    print("C- X Eksenine Göre Yansıt")
    print("D- Y Eksenine Göre Yansıt")
    print("\nQ- ÇIKIŞ")

    cevap = input("\nCevap: ").lower()

    if cevap == "q":
        print("Kapatılıyor...")
        break
    elif cevap not in ["a", "b", "c", "d", "q"]:
        print("Geçersiz Seçenek!")
        continue


    elif cevap == "a":
        try:
            kx = float(input("X Ekseni İçin Ölçekleme Katsayısını Giriniz: "))
            ky = float(input("Y Ekseni İçin Ölçekleme Katsayısını Giriniz: "))
        except ValueError:
            print("Hata: Lütfen geçerli bir değer giriniz!")
            continue

        ölçeklemeMatrisi = np.array([[kx,0],
                                    [0,ky]])         ## ÖNEMLİ
        YeniVektör = ölçeklemeMatrisi @ Vektör

    elif cevap == "b":
        try:
            Aderece = float(input("Döndürme Açısını Derece Cinsinden Giriniz: "))
        except ValueError:
            print("Hata: Lütfen geçerli bir değer giriniz!")
            continue
        Aradyan = np.radians(Aderece)  ## bu radyana çeviriyor direk

        döndürmeMatrisi = np.array([[np.cos(Aradyan), -np.sin(Aradyan)],
                                   [np.sin(Aradyan), np.cos(Aradyan)]])   ## döndürme matrisi budur

        YeniVektör = döndürmeMatrisi @ Vektör

    elif cevap == "c":
        XyansıtmaMatrisi = np.array([[1,0],
                                     [0,-1]])
        YeniVektör = XyansıtmaMatrisi @ Vektör

    elif cevap == "d":
        YyansıtmaMatrisi = np.array([[-1, 0],
                                     [0, 1]])
        YeniVektör = YyansıtmaMatrisi @ Vektör

    print("X Bileşeni: ", YeniVektör[0, 0])
    print("Y Bileşeni: ", YeniVektör[1, 0])
    print("Yeni Vektör Uzunluğu: ", (YeniVektör[0, 0] ** 2 + YeniVektör[1, 0] ** 2) ** 0.5)

    input("Karşılaştırma Grafiğini Görmek İçin ENTER'a Bas")

    karşılaştırmalı_vektör(Vektör,YeniVektör)


    devammı = input("\nAna Menüye Dönmek İster misiniz? (e/h): ").lower()
    if devammı == "e":
        continue

    print("Kapatılıyor...")
    break