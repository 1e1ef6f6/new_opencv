import cv2

path = "image/gojo.mp4"
cap = cv2.VideoCapture(path)

while cap.isOpened():
    check, frame = cap.read()  # check คือบูลลีน, frame คือ แคปเจอร์
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # flip = cv2.flip(frame, 1)
    # resize = cv2.resize(frame, (1280, 720))

    if check == True:

        cv2.imshow("output", gray)
        if cv2.waitKey(1) & 0xFF == ord("e"):
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()
