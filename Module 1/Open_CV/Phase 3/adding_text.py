import cv2
image = cv2.imread("test_image.png")
if image is not None:
    print("Image sucessfully uploaded")
else:
    print("Image could not be uploaded")

# Displaying Orignal Image
cv2.imshow("Orignal Image",image)

# Adding text or labels to images

cus_img = cv2.putText(image, text="African Monkey", org=(20,300), fontFace=cv2.FONT_HERSHEY_DUPLEX, fontScale= 1.2, color=(255,255,0), thickness=2)

# Displaying cutomized image

cv2.imshow("Customized Image",cus_img)
cv2.waitKey(0)
cv2.destroyAllWindows()