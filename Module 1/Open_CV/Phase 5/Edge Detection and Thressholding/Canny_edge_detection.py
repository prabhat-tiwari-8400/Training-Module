import cv2
image_path = input("Enter image path: ")
image = cv2.imread(image_path)
if image is not None:
    print("Image sucessfully uploaded")
else:
    print("Could not load the image !!")

# Displaying the orignal Image

cv2.imshow("Orignal Image",image)

# Detecting the edges and describing thressholds

edges = cv2.Canny(image, threshold1= 50, threshold2= 150)

cv2.imshow("Edge detected Image",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()