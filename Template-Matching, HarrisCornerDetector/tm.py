import cv2
import numpy as np


def harrisCornerDetector(img, result, alpha, t, dmin):
    
    rows, columns = img.shape

    # Array mit allen erkannten Eckpunkte
    corners = []

    # Iteriert durch die Pixel des Bildes
    for row in range(1, rows-1): 
        for col in range(1, columns-1):
            
            gx = np.abs((int(img[row,col+1]) - int(img[row, col-1]))/2)
            gy = np.abs((int(img[row+1,col]) - int(img[row-1, col]))/2)
            
            # Corner-Funktion
            crf = ((gx*gy)**2 - (gx*gy)) - (alpha * (gx + gy)**2)

            # Treshholding
            if crf > t:
                corners.append((row, col))    
    
    # Aufsteigende Liste der Eckpunkte
    corners.reverse()

    for curr_corner in corners:
        c_row, c_col = curr_corner
        # Iteriert durch die vorhandenen Ecken
        for corner in corners[corners.index(curr_corner)+1:len(corners)]:
            row, col = corner
            # Distanz zwischen der derzeitigen Ecke und weiteren
            d = np.sqrt((c_row - row)**2 + (c_col - col)**2)
            # Falls die Distanze niedriger ist als unser D-Minimum
            if d < dmin:
                corners.pop(corners.index(corner))        
    
    # Alle Eckpunkte die Rot markiert werden
    for corner in corners:
        result[corner] = (0, 0, 255)
        result[corner[0]-1, corner[1]] = (0, 0, 255)
        result[corner[0], corner[1]-1] = (0, 0, 255)
        result[corner[0]+1, corner[1]] = (0, 0, 255)
        result[corner[0], corner[1]+1] = (0, 0, 255)


img = cv2.imread("p07_harris.png")
cv2.imshow("Ergebnis", img)
result = cv2.imread("p07_harris.png")

# Image bevor Harris Corner Detector Filtern mit Gaußverfahren
img = cv2.GaussianBlur(img, (3,3), 0)
img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Alpha-Wert = 0.4 Threshold-Wert = 20000 D-Minimum = 10
harrisCornerDetector(img, result, 0.4, 20000, 10)

cv2.imshow("HCD", result)
cv2.imwrite("harris_corner_detector.png", result)
cv2.waitKey()
cv2.destroyAllWindows()