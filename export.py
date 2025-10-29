import cv2

path = "image/me.jpg"
img = cv2.imread(path, 1)
resize = cv2.resize(img, (400, 400))

cv2.imwrite("me2_output.png", resize)
cv2.imshow("export", resize)
cv2.waitKey(0)
cv2.destroyAllWindows()
