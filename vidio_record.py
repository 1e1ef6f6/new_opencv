import cv2

cap = cv2.VideoCapture(0)

fourcc = cv2.VideoWriter_fourcc(*"XVID")
result = cv2.VideoWriter("output.avi", fourcc, 10.0, (640, 480), True)

while cap.isOpened():
    check, frame = cap.read()  # check คือบูลลีน, frame คือ แคปเจอร์
    # gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    flip = cv2.flip(frame, 1)
    # # resize = cv2.resize(gray, (1280, 720))
    if check == True:
        cv2.imshow("output", flip)
        result.write(flip)
        if cv2.waitKey(1) & 0xFF == ord("e"):
            break

result.release()
cap.release()
cv2.destroyAllWindows()
