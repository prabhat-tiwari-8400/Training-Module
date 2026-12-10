import cv2
camera = cv2.VideoCapture(0)
frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
codec = cv2.VideoWriter_fourcc(*"mp4v")
recorder = cv2.VideoWriter("my_video.mp4",codec,20,(frame_width,frame_height))

while True:
    sucess, image = camera.read()
    if not sucess:
        break
    recorder.write(image)
    cv2.imshow("Recording Live",image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
print("Width:", frame_width)
print("Height:", frame_height)
print("Recorder opened:", recorder.isOpened())
recorder.write(image)
print("Frame saved")
camera.release()
recorder.release()
cv2.destroyAllWindows()