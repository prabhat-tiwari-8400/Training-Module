import cv2
image = cv2.imread("flower_image.png")
if image is not None:
    print("Image uploaded sucessfully")
else:
    print("Could not upload the image")

## Displaying original image

cv2.imshow("Original Image",image)

# Blurring the images 
blur_image = cv2.GaussianBlur(image,(7,7,),3)

# Displaying blurred images 

cv2.imshow("Blurred Image",blur_image)
cv2.waitKey(0)
cv2.destroyAllWindows()