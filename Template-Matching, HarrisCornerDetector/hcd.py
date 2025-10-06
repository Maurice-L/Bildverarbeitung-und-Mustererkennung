import cv2
import numpy 


def template_matching_ssd(ref, temp):

    # Bildeigenschaften vom Hauptbild
    ref_row, ref_col, d = ref.shape
    # Bildeigenschaften vom Zweitbild
    tem_row, tem_col, d = temp.shape
   
    # Leeres Array
    score = numpy.empty((ref_row - tem_row, ref_col - tem_col))
    
    # Iteriert durch die Pixel des Hauptbildes
    for x in range(0, ref_row - tem_row):
        for y in range(0, ref_col - tem_col):
            # Errechnet Ähnlichkeitsmaß
            diff = (ref[x:x + tem_row, y:y + tem_col] - temp) ** 2
            score[x, y] = diff.sum()

    result = numpy.unravel_index(score.argmin(), score.shape)

    return (result[1], result[0])


image = cv2.imread("p07_reference.png")
template = cv2.imread("p07_template.png")
height, width, dir = template.shape
# Ergebnis-Werte nach dem Template Matching
result = template_matching_ssd(image, template)
# Erstellt Rechteck mit den vorhandenen Ergebnis-Werten
cv2.rectangle(image, (result[0], result[1]), (result[0] + width, result[1] + height), (0,0,255), 2)

cv2.imshow("Ergebnis", image)
cv2.waitKey()
cv2.destroyAllWindows()