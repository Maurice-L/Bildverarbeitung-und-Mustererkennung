import cv2
import math
import numpy


def smooth(img):
    # Nutzung Kantenfilter als Vorverarbeitung
    image = cv2.GaussianBlur(img, (5,5), 0)
    image = cv2.Canny(img, 100, 200)
    return image


def paint(img, edges, color):
    # Bildeigenschaften
    rows, cols, dir = img.shape
    # Iteriert durch die Pixel des Bildes
    for x in range(0, rows):
        for y in range(0, cols):
            # Markiert die angegeben Punkte in der übergebene Farbe 
            if edges[x][y] != 0: img[x][y] = color
    return img


def hough(image, radius, treshold, distance):

    # Bildeigenschaften
    rows, cols = image.shape
    # Erstellt ein Akkumulator-Array und initialisiere mit 0
    akkumulator = numpy.zeros((rows, cols))
    # Erstellt ein Edges-Array und initialisiere mit 0
    edges = numpy.zeros((rows, cols))

    # Iteriert durch die Pixel des Bildes
    for x in range(0, rows):
        for y in range(0, cols):
            if image[x][y] != 0:
                for angle in range(0, 360):
                    # Durch Cos und Sin kann es Fehler geben beim Casten in Integer
                    # Suche alle Parameter für Geraden die durch einen Punkt gehen
                    try: akkumulator[int(x + radius * math.cos(angle))][int(y + radius * math.sin(angle))] += 1
                    except IndexError: continue
        
    # Koordinaten für die Mittelpunkte der gefundenen Kreise
    x_cen, y_cen = numpy.where(akkumulator >= treshold)
    
    # Iteriert durch alle Mittelpunkte der gefundenen Kreise
    for val in range(0, x_cen.size):
        
        # Überprüft ob der nahelingende Mittelpunkt eine bestimmte Distance einhält
        if(numpy.sum(edges[x_cen[val]: x_cen[val] + distance]) == 0):
            if(numpy.sum(edges[x_cen[val]: x_cen[val] - distance]) == 0):
                if(numpy.sum(edges[y_cen[val]: y_cen[val] + distance]) == 0):
                    if(numpy.sum(edges[y_cen[val]: y_cen[val] - distance]) == 0):        
                        # Iteriert durch den gefundenen Kreis
                        for delta in range(0,360):
                            # Speichert die Eckpunkte des Kreis für die spätere Markierung
                            edges[int(x_cen[val] + radius * math.cos(delta))][int(y_cen[val] + radius * math.sin(delta))] = 255

                        # Speichert den Mittelpunkt für die spätere Markierung
                        edges[x_cen[val]-1: x_cen[val]+1, y_cen[val]-1: y_cen[val]+1] = 255
                  
    return edges


# Bild zum Erkennen der verschiedenen Münzen
image = cv2.imread("p08_muenzen.png", cv2.IMREAD_GRAYSCALE)

# Radius: 1-Cent -> 23
# Radius: 2-Cent -> 25
# Radius: 5-Cent -> 31
eins = hough(smooth(image), 23, 160, 10)
zwei = hough(smooth(image), 25, 160, 20)
fünf = hough(smooth(image), 31, 160, 20)

print(eins.size)

# Bild mit den verschiedenen Markierungen der Münzen
img = cv2.imread("p08_muenzen.png")

# Markiert die verschiedenen Edges aus der Houghberechnung
img = paint(img, eins, [0, 0, 255])
img = paint(img, zwei, [208, 224, 64])
img = paint(img, fünf, [255, 0, 0])

cv2.imshow("Lösung", img)
cv2.waitKey()
cv2.destroyAllWindows()
