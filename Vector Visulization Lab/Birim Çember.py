import numpy as np
import matplotlib.pyplot as plt

radyanlar = np.linspace(0, 2*np.pi, 100)  ## 100 aralığa bölüyor 0 ve 360 arasını
Xçember = np.cos(radyanlar)  ## direk sin cos yapabiliyoz çünkü birim çizcez zaten,, 2 birimlik olsa mesela o zaman 2 ile çarpmak lazım
Yçember = np.sin(radyanlar)  ## noktaları oluşturuyoz yani sonra birleştirmek için

plt.plot(Xçember, Yçember, color='black')

### BİRİM ÇEMBER BU ŞEKİLDE ÇİZİLİYOR


rad0 = np.radians(0)
x0 = np.cos(rad0)
y0 = np.sin(rad0)
plt.quiver(0, 0, x0, y0, angles='xy', scale_units='xy', scale=1, color='red', label="0 Derece")

rad30 = np.radians(30)
x30 = np.cos(rad30)
y30 = np.sin(rad30)
plt.quiver(0, 0, x30, y30, angles='xy', scale_units='xy', scale=1, color='blue', label="30 Derece")

rad45 = np.radians(45)
x45 = np.cos(rad45)
y45 = np.sin(rad45)
plt.quiver(0, 0, x45, y45, angles='xy', scale_units='xy', scale=1, color='green', label="45 Derece")

rad60 = np.radians(60)
x60 = np.cos(rad60)
y60 = np.sin(rad60)
plt.quiver(0, 0, x60, y60, angles='xy', scale_units='xy', scale=1, color='orange', label="60 Derece")

rad90 = np.radians(90)
x90 = np.cos(rad90)
y90 = np.sin(rad90)
plt.quiver(0, 0, x90, y90, angles='xy', scale_units='xy', scale=1, color='purple', label="90 Derece")


plt.axis('equal')
plt.grid(True)
plt.legend()
plt.show()