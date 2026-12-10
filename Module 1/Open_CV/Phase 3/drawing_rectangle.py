import cv2
image = cv2.imread("test_image.png")
if image is not None:
    print("Image uploaded Sucessfully")
else:
    print("Image could not uploaded")

# Displaying orignal Image 
cv2.imshow("Orignal Image",image)

pt1 = (50,350)
pt2 = (250,200)
color = (0,0,255)
thickness = 3
img_focus_rectangle = cv2.rectangle(image, pt1, pt2, color, thickness)

# Displaying rectangled draw image

cv2.imshow("Reactangle Draw image",img_focus_rectangle)
cv2.waitKey(0)
cv2.destroyAllWindows()