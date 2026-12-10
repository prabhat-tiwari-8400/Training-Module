import cv2
image = cv2.imread("python_image.png")
if image is None:
    print("Error : Image Not Found")
else:
    print("Image uploaded Sucessfully")

# Displaying of image

cv2.imshow("Window Title",image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# for downloading the image 

if image is not None:
    sucess = cv2.imwrite("Output.jpg",image)
    if sucess:
        print("Image saved succesfully as 'Output.jpg'")
    else:
        print("f=Failed to save an image")


