import cv2
import numpy as np


def dialation(image, height):

    # Abfangen ob der Wert Ungerade ist 
    if height % 2 == 0:
        return

    # Generiert Struktur 
    struc = np.full((height, height), 255, np.uint8)

    # Halbierte Länge der Matrix 
    dir = int((height - 1) / 2)

    # Eigenschaften des Bildes
    rows, cols = image.shape
    # Vergleichsmatrix
    result = np.zeros((rows, cols), np.uint8)

    # Iteriert durch die Matrix und vergleicht diese
    for row in range(dir, rows - dir):
        for col in range(dir, cols - dir):
            if image[row, col] == struc[dir + 1, dir + 1]:
                for x in range(-dir, dir + 1):
                    for y in range(-dir, dir + 1):
                        result[row + x, col + y] = struc[x + dir, y + dir]

    return result


def erotion(image, height):

    # Abfangen ob der Wert Ungerade ist 
    if height % 2 == 0:
        return

    # Generiert Struktur 
    struc = np.full((height, height), 255, np.uint8)

    # Halbierte Länge der Matrix 
    dir = int((height - 1) / 2)

    # Eigenschaften des Bildes
    rows, cols = image.shape
    # Vergleichsmatrix
    result = np.copy(image)

    # Iteriert durch die Matrix und vergleicht diese
    for row in range(dir, rows - dir):
        for col in range(dir, cols - dir):
            same = True
            for x in range(-dir, dir + 1):
                for y in range(-dir, dir + 1):
                    if image[row + x, col + y] != struc[x + dir, y + dir]:
                        same = False
            if not same:
                result[row, col] = 0

    return result


def watershed(img):

    # Konvertiert das Bild in ein Graubild
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # Entfernt Rauschen
    kernel = np.ones((3, 3), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

    # Hintergrund erkennen
    bg = cv2.dilate(opening, kernel, iterations=3)

    # Vordergrund erkennen
    dist_transform = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
    ret, sure_fg = cv2.threshold(dist_transform, 0.7 * dist_transform.max(), 255, 0)

    # Erkennt unbekannte Regionen
    sure_fg = np.uint8(sure_fg)
    unknown = cv2.subtract(bg, sure_fg)
    # Marker bezeichnen
    ret, markers = cv2.connectedComponents(sure_fg)

    # Addiert die Marker, sodass der Hintergrund nicht Markerwert = 0 ist 
    markers = markers + 1

    # Alle unbekannten Regionen mit 0 überschreiben
    markers[unknown == 255] = 0
    markers = cv2.watershed(img, markers)

    # Hintergrund Marker 
    img[markers == 1] = [0, 0, 0]
    # Gummitiere Marker
    for i in range(2, markers.max() + 1):
        img[markers == i] = [255, 0, 0]

    return img


img = cv2.imread("p06_zahnrad.png", cv2.IMREAD_GRAYSCALE)
cv2.imshow("Erotion + Dialation", erotion(dialation(img, 7), 7).astype(np.uint8))
cv2.waitKey()
cv2.destroyAllWindows()

img = cv2.imread("p06_gummitiere.png")
cv2.imshow("final", watershed(img))
cv2.waitKey()
cv2.destroyAllWindows()