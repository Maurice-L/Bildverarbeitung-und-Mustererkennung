import cv2
import numpy as np


def region_growing(img, seed, result):
    
    # Abgearbeiteten Pixel
    processed = []
    # Pixel die im Bereich befinden
    seed_points = []
    seed_points.append((seed[1], seed[0]))
    gray = img[seed[1], seed[0]]

    while(len(seed_points) > 0):
        
        pixel = seed_points[0]

        # Errechnet die Region um den Saatpixel
        for i in range(-1, 2):
            for j in range(-1, 2):
                if gray - 20 < img[pixel[0]+i, pixel[1]+j] < gray + 20:
                    result[pixel[0]+i, pixel[1]+j] = 255

                    if not (pixel[0]+i, pixel[1]+j) in processed:
                        seed_points.append((pixel[0]+i, pixel[1]+j))

                    processed.append((pixel[0]+i, pixel[1]+j))
        seed_points.pop(0)

    cv2.imshow("Window", result)


# Wird aufgerufen bei einem Input
def on_click(event, x, y, flags, param):
    # Methodenaufruf durch linken Mausclick
    if event == cv2.EVENT_LBUTTONUP:
        region_growing(image, (x,y), erg)


# Eigenschaften des Bildes
image = cv2.imread("p05_gummibaeren.png", cv2.COLOR_BGR2GRAY)
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
rows, columns = image.shape
erg = np.zeros((rows, columns), np.uint8)

# Fenster mit EventHandler
cv2.namedWindow("Window")
cv2.setMouseCallback("Window", on_click)

# Wartet auf Event
x = 0
while x!=113:
    cv2.imshow("Window", image)
    x = cv2.waitKey(0)

cv2.destroyAllWindows()