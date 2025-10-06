import numpy
import cv2
import math


img = cv2.imread("p04_apfelbaum.png", cv2.IMREAD_GRAYSCALE)


def gaußfilter(n, s):
    # Matrix mit Werte für Gaußfilter
    matrix = []

    # Hablierte Länge fürs iterieren durch Matrix
    t = int((2 * n + 1) / 2)

    # Iteriert durch die Matrix und errechnet Werte
    for x in range(-t, t + 1):
        row = []
        for y in range(-t, t + 1):
            skalar = 1 / (2 * math.pi * s**2)
            exponent = -(x**2 + y**2) / (2 * s**2)
            row.append(skalar * math.e**exponent)
        matrix.append(row)

    # Errechnet die Fertigen Werte durch Summe
    summe = sum(sum(matrix, []))
    for x in range(0, 2 * n + 1):
        for y in range(0, 2 * n + 1):
            matrix[x][y] *= 1 / summe

    return numpy.array(matrix)


def sobelfilter(image):
    
    # Eigenschaften des Bildes
    rows, columns = image.shape
    
    # Anwendunger der Sobel-X-Fitlermaske auf dem Bild mit filter2D()
    sobel_x = cv2.filter2D(image, 0, numpy.array([[-1, 0, 1],[-2, 0, 2],[-1, 0, 1]]))
    # Anwendunger der Sobel-Y-Fitlermaske auf dem Bild mit filter2D()
    sobel_y = cv2.filter2D(image, 0, numpy.array([[-1, -2, -1],[0, 0, 0],[1, 2, 1]]))
    
    # Gradientenbetrag
    betrag = numpy.full((rows, columns), 0, numpy.uint8)
    # Gradientenrichtung
    richtung = numpy.full((rows, columns), 0, numpy.uint8)
    
    # Iteriert durch die Pixel und berechnet den Betrag und Richung 
    for x in range(rows):
        for y in range(columns):
            betrag[x, y] = numpy.sqrt(sobel_x[x, y] ** 2 + sobel_y[x, y] ** 2).astype(numpy.uint8)
            richtung[x, y] = numpy.arctan2(sobel_x[x, y], sobel_y[x, y])

    return (betrag, richtung)


def non_maxima_suppression(sobel_result):
    
    # Gradientbetrag und Richtung aus Parameter
    betrag, richtung = sobel_result
    
    # Eigenschaften des Bildes Gradientbetrag
    rows, cols = betrag.shape
    # Winkel der durch die Gradientwinkel berechnet wird
    angle = richtung * 180 / numpy.pi
    angle[angle < 0] += 180
    # Matrix mit Ergebniswerten 
    erg = numpy.zeros((rows, cols), numpy.uint8)

    # Iteriert durch die Pixel des Bildes
    for x in range(1, rows - 1):
        for y in range(1, cols - 1):
            q = 255
            r = 255

            # Winkelbetrag: 0
            if (0 <= angle[x, y] < 22.5) or (157.5 <= angle[x, y] <= 180):
                q = betrag[x, y + 1]
                r = betrag[x, y - 1]
            # Winkelbetrag: 45
            elif 22.5 <= angle[x, y] < 67.5:
                q = betrag[x + 1, y - 1]
                r = betrag[x - 1, y + 1]
            # Winkelbetrag: 90
            elif 67.5 <= angle[x, y] < 112.5:
                q = betrag[x + 1, y]
                r = betrag[x - 1, y]
            # Winkelbetrag: 135
            elif 112.5 <= angle[x, y] < 157.5:
                q = betrag[x - 1, y - 1]
                r = betrag[x + 1, y + 1]

            if (betrag[x, y] >= q) and (betrag[x, y] >= r):
                erg[x, y] = betrag[x, y]
            else:
                erg[x, y] = 0

    return erg


def hysterese(image, t_high, t_low):
    
    # Eigenschaften des Bildes
    rows, cols = image.shape
    
    # Iteriert durch die Pixel des Bildes
    for x in range(0, rows):
        for y in range(0, cols):
            
            # Thresholding T-High
            if image[x][y] > t_high:
                image[x][y] = 255
            # Thresholding T-Low
            elif image[x][y] < t_low:
                image[x][y] = 0
            # Hysterese 
            else:
                for x in range(-1, 2):
                    for y in range(-1, 2):
                        if (image[x][y] == t_high) or (image[x][y] <= t_high and image[x][y] >= t_low):
                            image[x][y] = 255
                
    return image


# -1 Standerwert für Depth bei filter2D()
cv2.imshow("Ergebnis", hysterese(non_maxima_suppression(sobelfilter(cv2.filter2D(img, -1, gaußfilter(1, 5.5)))), 150, 80))
cv2.waitKey()
cv2.destroyAllWindows()
