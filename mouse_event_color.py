import cv2
#สีของ OpenCV จะไม่ใช่เป็น RGB แต่จะเป็น BGR


path = "image/me.jpg"
img = cv2.imread(path)
resize = cv2.resize(img, (1280, 720))

def clickPosition(event, x,y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        blue = img[x, y, 0]
        green = img[x, y, 1]
        red = img[x, y, 2]

        # text = "X=" + str(x) + " ," + "Y=" + str(y)
        text = "B=" + str(blue) + ", " + "G=" + str(green) + ", " + "R=" + str(red)
        cv2.putText(resize, text, (x,y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), cv2.LINE_4)
        cv2.imshow("output", resize)


cv2.imshow("output", resize)
cv2.setMouseCallback("output", clickPosition)
cv2.waitKey(0)
cv2.destroyAllWindows()