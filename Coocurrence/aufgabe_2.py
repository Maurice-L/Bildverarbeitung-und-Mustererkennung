import numpy
import cv2


def dimensions():
    # Übergibt die Dimensionen von einem Bild aus unserer Bildreihe
    return cv2.imread("images/0.jpg", cv2.IMREAD_GRAYSCALE).shape


def vector(matrix):
    # Übergibt ein 1-Dimensionales Array aus unseren ursprünglichen 2-Dimensionales Array
    return matrix.flatten()


def average(quantity):

    # Durchschnittsbild mit Dimensionen unserer Bildreihe
    average = numpy.zeros(dimensions())

    # Iteriert durch alle Bilder unserer Bildreihe
    for i in range(0, quantity-1):

        # Liest das derzeitige Bild ein
        img = cv2.imread("images/" + str(i) + ".jpg", cv2.IMREAD_GRAYSCALE)
        # Anzahl Rows,Columns des derzeitigen Bildes
        rows, cols = img.shape

        # Iteriert durch die Pixel des derzeitigen Bildes
        for x in range(0, rows-1):
            for y in range(0, cols-1):
                # Summiert den Pixelwert
                average[x][y] += img[x][y]

    # Übergibt unser Durchschnitt -> Summiertes Bild durch die Anzahl der Bilder
    return (average / quantity)


def analysis(quantity):

    # Durschnittsbild
    average_img = average(quantity)

    # Iteriert durch die Bilder unserer Bildreihe
    for i in range(0, quantity-1):
        # Liest das derzeitige Bild ein
        img = cv2.imread("images/" + str(i) + ".jpg", cv2.IMREAD_GRAYSCALE)
        # Erstellt MN-Vector aus dem derzeitigen MN-Bild
        img_vector = vector(img)
        # Errechnet Differenzmatrix -> Bild - Durchschnittsbild
        diff_matrix = numpy.subtract(img, average_img)
        # Errechnet unsere Kovarianzmatrix mit numpy.cov()
        cov_matrix = numpy.cov(diff_matrix)
        # Berechnung der Eigenwerte mit numpy.linalg.svd()
        values = numpy.linalg.svd(cov_matrix)
        
    return 


cv2.imshow("Lösung", average(15))
cv2.waitKey()
cv2.destroyAllWindows()
