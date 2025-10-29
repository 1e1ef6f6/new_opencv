import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read() #ret คือบูลลีน, frame คือ แคปเจอร์
    flip = cv2.flip(frame, 1)
    resize = cv2.resize(flip,(1280, 720))
    cv2.imshow("output", resize)

    if cv2.waitKey(1) & 0xFF == ord("e"):
        break

cap.release()
cv2.destroyAllWindows()