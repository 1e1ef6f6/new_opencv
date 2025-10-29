import cv2 as cv

path = "image/me.jpg"
img = cv.imread(path, 1)
resize = cv.resize(img,(400, 400))


cv.imshow("resize",resize)
cv.waitKey(0)
cv.destroyAllWindows()
print(resize)
