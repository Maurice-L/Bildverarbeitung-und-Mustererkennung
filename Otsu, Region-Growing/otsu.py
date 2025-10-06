import cv2
import numpy as np


def histogram(img, n):

    rows, columns = img.shape

    # max gray value
    max_gray = 0

    # Iteriert durch die Pixel des Bildes
    for row in range(0, rows):
        for col in range(0, columns):
            gray = img[row, col]
            if gray > max_gray:
                max_gray = gray
            
    # Liste mit der Größe der maximalen Anzahl an Grauwerten
    histogram = [0 for y in range(0, n)]
    
    # Iteriert durch die Pixel des Bildes
    for row in range(0, rows):
        for col in range(0, columns):
            # Errechnet die Anzahl eines Grauwertes
            if max_gray < n:
                gray = img[row, col]
                histogram[gray] += 1
            # Skaliert den Wert sobalt dieser größer als N
            else:
                gray = img[row, col]
                histogram[(n - 1) - gray % (n - 1)] += 1
            
    return histogram


def thresholding(img, value):

    rows, columns = img.shape

    # Iteriert durch die Pixel des Bildes
    for row in range(rows):
        for col in range(columns):
            
            # Tresh-Holding
            if(img[row, col] > value):
                img[row, col] = 0
            else:
                img[row, col] = 255

    return img

def otsu(img):
    
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    rows, columns = img.shape
    histo = histogram(img, 255)

    # Maximaler T-Wert
    k = 255

    # Liste der Größe T mit allen Pixelwerten der Klasse C1
    c1_values = [0 for x in range(k)]
    # Liste der Größe T mit allen Pixelwerten der Klasse C2
    c2_values = [0 for x in range(k)]

    c1_sum = 0
    for x in range(k):
        # Summiert die Histogrammwerte von 0 bis T
        c1_sum += histo[x]
        c1_values[x] = c1_sum
        # Summiert die Histogrammwerte von T+1 bis K-1
        c2_sum = 0
        for y in range(x+1, k):
            c2_sum += histo[y]
        c2_values[x] = c2_sum

    # Liste mit allen Mittelwerte der Klasse C1 und C2
    t1_mean = [0 for x in range(k)]
    t2_mean = [0 for x in range(k)]

    t1_sum = 0
    for x in range(k):
        # Errechnet den Mittelwert der Klasse C1
        t1_sum += x*histo[x]

        # Division durch 0 Verhindern
        if(c1_values[x] == 0): t1_mean[x] = 0
        else: t1_mean[x] = (t1_sum/c1_values[x])
        
        # Errechnet den Mittelwert der Klasse C2
        t2_sum = 0
        for y in range(x+1, k):
            t2_sum += y*histo[y]
        
        # Division durch 0 Verhindern
        if(c2_values[x] == 0): t2_mean[x] = 0
        else: t2_mean[x] = (t2_sum/c2_values[x])

    # Liste mit der größe von T-Werten allen Varianzwerten 
    variance = [0 for x in range(k)]

    # Maximale Varianzwert 
    max_var  = 0
    t = 0

    # Errechnet den Varianz Wert 
    for x in range(k):
        variance[x] = (1/((rows * columns)**2)) * c1_values[x] * c2_values[x] * ((t1_mean[x] - t2_mean[x])**2)
        # Errechnet sich den höchsten Varianz- und T-Wert
        if(variance[x] > max_var):
            t = x
            max_var = variance[x]

    return thresholding(img, t)


img = cv2.imread("p05_gummibaeren.png")
cv2.imshow("Otsu", otsu(img))
cv2.waitKey()
cv2.destroyAllWindows()