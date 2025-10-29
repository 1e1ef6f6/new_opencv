import cv2
import datetime

path = "image/gojo.mp4"
cap = cv2.VideoCapture(path)

while cap.isOpened():
    check, frame = cap.read()  # ret คือบูลลีน, frame คือ แคปเจอร์
    # flip = cv2.flip(frame, 1)
    # resize = cv2.resize(frame, (1280, 720))
    currentdate = str(datetime.datetime.now())
    cv2.putText(frame, currentdate, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), cv2.LINE_4)
    cv2.imshow("output", frame)
    if check == True:
        
        if cv2.waitKey(1) & 0xFF == ord("e"):
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()
