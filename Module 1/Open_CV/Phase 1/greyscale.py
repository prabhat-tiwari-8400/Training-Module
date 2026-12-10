import cv2
image = cv2.imread("python_image.png")
if image is not None:
    grey_Scale_image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    print("Image Sucessfully converted to greyscale")

    # Displaying grey scale image to verify

    cv2.imshow("Orignal Image",image)
    cv2.imshow("Greyscaled Image",grey_Scale_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image can not be converted to grey scale")
