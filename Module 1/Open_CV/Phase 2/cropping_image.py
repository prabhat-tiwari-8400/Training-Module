import cv2
image = cv2.imread("Python_Image.jpg")

if image is not None:
    print("Image sucessfully uploaded")
else:
    print("Couldn't upload this image")

cropped = image[100:200,50:150]
cv2.imshow("Orignal Image",image)
cv2.imshow("Cropped_Image",cropped)
cv2.waitKey(0)
cv2.destroyAllWindows()