import cv2
import numpy

path = "image/me.jpg"
img = cv2.imread(path)
resize = cv2.resize(img, (1280, 720))

def clickPosition(event, x,y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        blue = img[x, y, 0]
        green = img[x, y, 1]
        red = img[x, y, 2]
        cv2.imshow("output", resize)


cv2.imshow("output", resize)
cv2.setMouseCallback("output", clickPosition)
cv2.waitKey(0)
cv2.destroyAllWindows()