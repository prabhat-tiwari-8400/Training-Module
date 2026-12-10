import cv2
image = cv2.imread("test_image.png")
if image is not None:
    print("Image sucessfully uploaded")
else:
    print("Image could not be uploaded")

# Flipping Horizontally
flipped_horizontal = cv2.flip(image,1)

# Flipping Vertivally

flipped_vertical = cv2.flip(image,0)

# Flipping both vertically and Horizontally

flipped_both = cv2.flip(image,-1)

# Displaying all these flipped images as well as orignal image

cv2.imshow("Original Image",image)
cv2.imshow("Horizontal Flipped Image",flipped_horizontal)
cv2.imshow("Vertical Flipped Images",flipped_vertical)
cv2.imshow("Flip Both Horiz and Vert",flipped_both)
cv2.waitKey(0)
cv2.destroyAllWindows()