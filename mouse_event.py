import cv2

path = "image/me.jpg"
img = cv2.imread(path)

def clickPosition(event, x,y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        text = "X=" + str(x) + " ," + "Y=" + str(y)
        cv2.putText(img, text, (x,y), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), cv2.LINE_4)
        cv2.imshow("output", img)

cv2.imshow("output", img)
cv2.setMouseCallback("output", clickPosition)
cv2.waitKey(0)
cv2.destroyAllWindows()