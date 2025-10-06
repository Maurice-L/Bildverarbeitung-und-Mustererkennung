import cv2
import numpy


def linear_matrix(size):
    # Lineare Matrix
    matrix = []

    # Iteriert durch die größe der Matrix und füllt diese mit 1 
    for i in range(2 * size + 1):
        row = []
        for j in range(2 * size + 1):
            row.append(1)
        matrix.append(row)

    return matrix


def binomial_matrix(size):
    vector = (numpy.poly1d([0.5, 0.5])**(2*size)).coeffs
    
    # Skalar für den kleinsten Vektorwert
    s = 1 / (vector[0] * vector[0])

    # Binomial Matrix
    matrix = []

    # Iteriert durch die größe der Matrix und füllt diese mit Werten
    for i in range(2*size+1):
        row = []
        for j in range(2*size+1):
            row.append(int((vector[i] * vector[j]) * s))
        matrix.append(row)
    return matrix


def linear(filter):
    
    # Einlesen der Werte des Bildes
    img = cv2.imread("p03_nilpferd.jpg", cv2.IMREAD_GRAYSCALE)
    rows, columns = img.shape
    
    # Überprüft ob Matrixlänge ungleich 2
    if len(filter) % 2 == 0:
        return
    
    # Halbiert die Dimension der Matrixlänge
    n = int(len(filter) / 2)

    # Iteriert durch die Pixel mit N-Padding
    for row in range(n, rows - n):
        for col in range(n , columns - n):
            
            # Liste mit Werten der Filter-Maske
            filter_values = []

            # Iteriert durch die Filter-Maske
            for x in range(-n, n + 1):
                for y in range(-n, n + 1):
                    filter_values.append( filter[x][y] * img[row + x][col + y] )

            # sum(sum(array, [])) => Errechnet die Summe eines 2-Dimensionales Arrays
            # Errechnet den neuen Wert für den Pixel des Bildes
            img[row][col] = sum(filter_values) / sum(sum(filter, []))
   
    return img


def median(filter):
    
    # Skalar für den kleinsten Vektorwert
    img = cv2.imread("p03_nilpferd.jpg", cv2.IMREAD_GRAYSCALE)
    rows, columns = img.shape
    
    # Halbiert die Dimension der Matrixlänge
    n = int((len(filter) / 2)) 
    
    # Iteriert durch die Pixel mit N-Padding
    for row in range(n, rows - n):
        for column in range(n , columns - n):
            
            # Liste mit Werten der Filter-Maske
            filter_values = []
            
            # Iteriert durch die Filter-Maske
            for x in range(-n, n + 1):
                for y in range(-n, n + 1):
                    # Fügt die Elemente der Filter-Maske mit der Anzahl der Elemente hinzu
                    for a in range(0, filter[x][y]):
                        filter_values.append(img[row + x][column + y])
             
            # Sortiert die Elemente der Filter-Liste und ersetzt den Pixel mit den errechnetet Median-Wert
            filter_values.sort()
            img[row][column] = filter_values[int(len(filter_values)/2)]
            
    return img


#cv2.imshow("Linear", linear(linear_matrix(1)))
#cv2.imshow("Binomial", linear(binomial_matrix(1)))
cv2.imshow("Median", median([[1,2,1], [2,4,2], [1,2,1]]))
cv2.waitKey()
cv2.destroyAllWindows()
