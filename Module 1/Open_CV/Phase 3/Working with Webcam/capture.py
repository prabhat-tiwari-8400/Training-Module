import cv2
cap = cv2.VideoCapture(1)
while True:
    ret, frame = cap.read()    # it return true or false
    if not ret:
        print("Could Not read Frame")
        break
    cv2.imshow("Webcam feed",frame)
    if cv2.waitKey(1) & 0xFF ==ord('q'):
        print("Quitting.....")
        break
cap.release()
cv2.destroyAllWindows