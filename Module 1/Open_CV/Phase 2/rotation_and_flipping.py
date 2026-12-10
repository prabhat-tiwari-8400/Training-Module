import cv2
image = cv2.imread("test_image.png")

if image is not None:
    print("Sucessfully !, Image Uploaded")
else:
    print("Image could not be upload")

(h,w) = image.shape[:2]
center = (w//2, h//2)
M = cv2.getRotationMatrix2D(center, 90, 1.0)
rotated = cv2.warpAffine(image, M, (w,h))

# Showing both image to check the differences

cv2.imshow("Orignal Image",image)
cv2.imshow("Flipped Image",rotated)
cv2.waitKey(0)
cv2.destroyAllWindows()