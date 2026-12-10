import cv2
image = cv2.imread("edge_test_image.png")
if image is not None:
    print("Image Sucessfully Uploaded")
else:
    print("Could Not load the image !!")

ret, thres_img = cv2.threshold(image, 120, 255, cv2.THRESH_BINARY)

# Displaying orignal image

cv2.imshow("Orignal Image",image)

# Displaying thress Hold Images

cv2.imshow("Thresshold Image",thres_img)
cv2.waitKey(0)
cv2.destroyAllWindows()


