import cv2
import numpy

img = cv2.imread("praktikum_01_schatten.jpg")
rows, columns, dims = img.shape

# Listen mit allen U- und V-Werten eines Bildes
# Benötigt zur Berechnung von Mittelwert und Standartabweichung
u_werte = []
v_werte = []

for row in range(0, rows):
    for col in range(0, columns):
        R = (img[row, col][2] / 255) ** (1 / 2.2)
        G = (img[row, col][1] / 255) ** (1 / 2.2)
        B = (img[row, col][0] / 255) ** (1 / 2.2)
        Y = (0.299 * R) + (0.587 * G) + (0.114 * B)
        U = 0.493 * (B - Y)
        V = 0.877 * (R - Y)
        u_werte.append(U)
        v_werte.append(V)

# Numpy.mean()  =>  Berechnet Mittelwert
mittelwert_u = numpy.mean(u_werte)
mittelwert_v = numpy.mean(v_werte)
# Numpy.std()   =>  Berechnet Standardabweichung
standardabweichung_u = numpy.std(u_werte)
standardabweichung_v = numpy.std(v_werte)

for row in range(0, rows):
    for col in range(0, columns):
        R = (img[row, col][2] / 255) ** (1 / 2.2)
        G = (img[row, col][1] / 255) ** (1 / 2.2)
        B = (img[row, col][0] / 255) ** (1 / 2.2)
        Y = (0.299 * R) + (0.587 * G) + (0.114 * B)
        U = 0.493 * (B - Y)
        V = 0.877 * (R - Y)
        if U > (mittelwert_u + standardabweichung_u): 
            T1 = 255
        else: 
            T1 = 0
        if V > (mittelwert_v - standardabweichung_v): 
            T2 = 0
        else: 
            T2 = 255
        if T1 == 255 and T2 == 255: 
            img[row, col] = 255
        else: 
            img[row, col] = 0

cv2.imshow("Loesung", img)
cv2.waitKey()
cv2.destroyAllWindows()