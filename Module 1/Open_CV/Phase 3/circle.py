import cv2
image = cv2.imread("test_image.png")
if image is not None:
    print("Sucessfully Image uploded")

else:
    print("Image could not be uploaded")

# Displaying orignal Image

cv2.imshow("Orignal Image",image)

# Describing circle points

center = (100,200)   # (x,y where x meand shifting towards left and y means shifting Down)
radius = 50
color = (255,0,0)
thickness = -1   # for filling color
circle_image = cv2.circle(image, center, radius, color, thickness)

# Displaying circle draw image

cv2.imshow("Circled Draw image",circle_image)
cv2.waitKey(0)
cv2.destroyAllWindows()