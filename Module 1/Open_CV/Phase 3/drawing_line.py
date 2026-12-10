import cv2
image = cv2.imread("test_image.png")

if image is not None:
    print("Image sucessfully uploaded")
else:
    print("Image could not be uploaded")

# Displaying Orignal Image 

cv2.imshow("Orignal Image",image)

pt1 = (50,100)
pt2 = (300,100)
color = (255,0,0)
thickness = 4

line = cv2.line(image, pt1, pt2, color, thickness)

# Displaying image 

cv2.imshow("Line draw Image",line)
cv2.waitKey(0)
cv2.destroyAllWindows()