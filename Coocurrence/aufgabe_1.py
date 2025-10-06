import numpy
import cv2


def max_grey(img): 

    # Anzahl Rows,Columns des Bildes
    rows, cols = img.shape
    max_grey = 0
    
    # Iteriert durch die Pixel des Bildes
    for x in range(0, rows):
        for y in range(0, cols):
            # Überprüft ob derzeitige Grauwert größer ist
            if max_grey < img[x][y]:
                # Überschreibt den maximalen Grauwert mit neuen Grauwert
                max_grey = img[x][y]

    # Übergibt den maximalen Grauwert des Bildes
    return max_grey


def cooccurence(img, alpha, d = 1):

    # Anzahl Rows,Columns des Bildes
    rows, cols = img.shape
    # Maximaler Grauwert des Bildes für Matrix
    max = max_grey(img)

    # Abbruch wenn unser Winkel-Parameter falsch ist
    if alpha not in (0, 45, 90, 135):
        return

    # Erstellt eine Leere Co-currence Matrix mit maximalen Grauwert-Größe
    matrix = numpy.zeros((max + 1, max + 1))

    # Iteriert durch die Pixel des Bildes mit Padding von 1
    for row in range(1, rows-1):
        for col in range(1, cols-1):

            # Startpunkt P1 mit Grauwert G1
            p1 = img[row][col]
            # Endpunkt P2 mit Grauwert G2
            p2 = 0  

            # Festlegung des Punktes nach unseren Winkel
            if alpha == 0: p2 = img[row+d][col]
            if alpha == 45: p2 = img[row+d][col-d]
            if alpha == 90: p2 = img[row][col-d]
            if alpha == 135: p2 = img[row-d][col-d]
            
            # Erhöht unsere Anzahl in unserer Co-currence Matrix
            matrix[p1][p2] += 1
    
    # Übergibt unsere Co-currence Matrix (noch nicht Normalisiert)
    return matrix


def normalize(matrix):

    # Summe aller Grauwertkombinationen
    sum = 0

    # Iteriert durch übergebende Co-currence Matrix
    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            # Summiert die Grauwertkombination
            sum += matrix[row][col]

    # Errechnet unsere normalisierte Co-currence Matrix
    normalized_matrix = (1/sum) * matrix

    # Übergibt unsere normalisierte Co-currence Matrix
    return normalized_matrix


def contrast(matrix):

    # Summierter Konstrastwert
    con = 0

    # Iteriert durch normalisierte Co-currence Matrix
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            # Summiert den errechneten Konstrastwert
            con += (i-j)**2 * matrix[i][j]

    # Übergibt unseren Kontrastwert
    return con


def entropy(matrix):

    # Summierter Entropiewert
    ent = 0

    # Iteriert durch normalisierte Co-currence Matrix
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            # Überprüft ob unser Wert Positiv ist -> Fehler bei Log()
            if (matrix[i][j] > 0):
                # Summiert den errechneten Entropiewert
                ent += matrix[i][j] * numpy.log(matrix[i][j])

    # Übergibt unseren negierten Entropiewert
    return ent * -1


def homogeneity(matrix):

    # Summierter Homogenitätswert
    hom = 0

    # Iteriert durch normalisierte Co-currence Matrix
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            # Überprüft ob unser (I-J)-Wert Negativ ist 
            if (i-j) < 0:
                # Negiert unseren Wert ins Positive
                val = -1 * (i-j)    
                # Summiert den errechneten Homogenitätswert
                hom += matrix[i][j] / (1 + val)
            else:
                # Summiert den errechneten Homogenitätswert
                hom += matrix[i][j] / (1 + (i-j))
    
    # Übergibt unseren Homogenitätswert
    return hom


img_1 = cv2.imread("p09_teil1_gras.jpg", cv2.IMREAD_GRAYSCALE)
img_2 = cv2.imread("p09_teil1_ziegel.jpg", cv2.IMREAD_GRAYSCALE)

cv2.imshow("Lösung", cooccurence(img_2, 0))
cv2.waitKey()
cv2.destroyAllWindows()