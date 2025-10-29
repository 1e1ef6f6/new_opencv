import cv2

path = "image/gojo.mp4"
cap = cv2.VideoCapture(path)

while cap.isOpened():
    check, frame = cap.read()  # ret คือบูลลีน, frame คือ แคปเจอร์
    # flip = cv2.flip(frame, 1)
    # resize = cv2.resize(frame, (1280, 720))

    if check == True:
        cv2.imshow("output", frame)
        if cv2.waitKey(1) & 0xFF == ord("e"):
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()
