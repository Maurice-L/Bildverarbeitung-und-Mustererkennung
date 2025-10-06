from random import randrange
import cv2

"""
Methode die Kacheln der Größe N*N
von einem Bild in ein anderes Bild überschreibt.
Die Kacheln werden zufällig aus dem zweiten Bild entnommen.
"""
def kacheln(n = int):
    # Bilder einlesen
    vordergrund = cv2.imread("p02_teil1_sonne.jpg")
    hintergrund = cv2.imread("p02_teil1_minden.jpg")
    # Spezifische Werte der Bilder 
    vor_rows, vor_columns, vor_dimensions = vordergrund.shape
    hin_rows, hin_columns, hin_dimensions = hintergrund.shape
    
    for col in range(n, hin_columns + 1, n * 2):
        for row in range(n, hin_rows + 1, n * 2):
            ## Zufällige Startwerte im Vordergrundbild
            x_wert = randrange(vor_rows - n)
            y_wert = randrange(vor_columns - n)
            ## Ersetzt eine komplette Reihe vom Hintergrund mit einer zufälligen Reihe aus dem Vordergrund
            hintergrund[row - n: row, col - n: col] = vordergrund[x_wert: x_wert + n, y_wert: y_wert + n]
    
    # Lösungsbildanzeige 
    cv2.imshow("Loesung", hintergrund)
    cv2.waitKey()
    cv2.destroyAllWindows()


"""
Methode zur Berechnung des Histogramms eines Bildes.
Das Ergebnis ist eine Liste mit N-Anzahl Grauwerten.
Beispielbild: p02_teil2_steine.jpg
"""
def histogramm(n = int):
    # Bild einlesen
    bild = cv2.imread("p02_teil2_steine.jpg")
    # Spezifische Werte des Bildes 
    rows, columns, dimensions = bild.shape
    
    # Maximale Anzahl an Grauwerten
    max_grau = 0
    for row in range(0, rows):
        for column in range(0, columns):
            pixel = bild[row][column]
            grau = pixel[0]
            if grau > max_grau:
                max_grau = grau
            
    # Liste mit N-Grauwerten
    histo = [0] * n
    
    # Iterieren durch die Zeilen, Reihen des Bildes
    for row in range(0, rows):
        for column in range(0, columns):
            # Derzeitiger Pixel mit Grauwert wird in die Liste aufgenommen
            if max_grau < n:
                pixel = bild[row][column]
                grau = pixel[0]
                histo[grau] += 1
            else:
                # Falls der maximale Grauwert höher als die Anzahl an Grauwerte ist
                pixel = bild[row][column]
                grau = pixel[0]
                histo[(n - 1) - grau % (n - 1)] += 1
            
    return histo


"""
Methode die ein Histogramm mit N-Grauwerten
in ein kumulatives Histogramm convertiert.
Verwendung der histogramm() Methode zur Errechnung
des ursprünglichen Histogramms.
"""
def kumulatives_histogramm(n = int):
    # Liste mit N-Grauwerten
    k_histogramm = [0] * n
    # Ursprüngliche Histogramm
    histo = histogramm(n)
    
    # Iteratieren durch das Histogramm
    for i in range(0, len(histo)):
        if i == 0:
            k_histogramm[i] = histo[i]
        else:
            # Summieren der Grauwerte des Histogramm
            k_histogramm[i] = k_histogramm[i - 1] + histo[i]
    return k_histogramm


"""
Methode die ein kumulatives Histogramm mit N-Grauwerten 
linerisiert. Verwendung der kumulatives_histogramm() Methode
zur Errechnung des ursprünglichen kumulativen Histogramm.
"""
def histogramm_linerisierung(n = int):
    # Liste mit N-Grauwerten
    l_histogramm = [0] * n
    # Ursprüngliches kumulatives Histogramm
    k_histogramm = kumulatives_histogramm(n)

    # Iterieren durch das kumulative Histogramm
    for i in range(0, n):
        # Errechnung der Linerisierung für das Histogramm
        l_histogramm[i] = round(k_histogramm[i] * ((n - 1) / (max(k_histogramm))))
    return l_histogramm


kacheln(int(input("Kacheln N-Anzahl: ")))
print(histogramm(int(input("Grauwerte N-Anzahl: "))))
print(kumulatives_histogramm(int(input("Grauwerte N-Anzahl: "))))
print(histogramm_linerisierung(int(input("Grauwerte N-Anzahl: "))))