import cv2 as cv

path = "image/me.jpg"
img = cv.imread(path)
print(img)

y1, y2 = 100, 300
x1, x2 = 150, 450
roi = img[y1:y2, x1:x2]

grayscale = cv.cvtColor(roi, cv.COLOR_BGR2GRAY)
cv.imshow("TEST!", grayscale)
cv.waitKey(0)
cv.destroyAllWindows()