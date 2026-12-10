import cv2
import numpy as np
image = cv2.imread("flower_image.png")
if image is not None:
    print("Image sucessfully Uploaded")
else:
    print("Could not load the image !")

# Displaying the orignal image

cv2.imshow("Orignal Image",image)
Sharpen_kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])
sharpened = cv2.filter2D(image, -1, Sharpen_kernel)

# Displaying sharpend images 

cv2.imshow("Sharpened Image",sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()