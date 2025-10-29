import cv2
import numpy
#สีของ OpenCV จะไม่ใช่เป็น RGB แต่จะเป็น BGR


path = "me2_output.png"
img = cv2.imread(path)
resize = cv2.resize(img, (1280, 720))

def clickPosition(event, x,y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        blue = img[x, y, 0]
        green = img[x, y, 1]
        red = img[x, y, 2]

        imgcolor = numpy.zeros([300, 300, 3],numpy.uint8)
        imgcolor[:] = [blue, green, red]
        cv2.imshow("Result", imgcolor)


cv2.imshow("output", img)
cv2.setMouseCallback("output", clickPosition)
cv2.waitKey(0)
cv2.destroyAllWindows()