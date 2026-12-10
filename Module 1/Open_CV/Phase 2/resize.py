import cv2
image = cv2.imread("Python_Image.jpg")
if image is not None:
    print("Image is found")
else:
    print("Image is not found")
resized_image = cv2.resize(image, (300,300))

cv2.imshow("Original Image",image)
cv2.imshow("Resized image",resized_image)
cv2.waitKey(0)
cv2.destroyAllWindows()