import cv2
image_1 = cv2.imread("circle.png")
image_2 = cv2.imread("square.png")


## Displaying orignal images

cv2.imshow("Orignal Image",image_1)
cv2.imshow("Orignal Second Image",image_2)

# Grey Scale these images
Grey_1 = cv2.cvtColor(image_1,cv2.COLOR_BGR2GRAY)
Grey_2 = cv2.cvtColor(image_2,cv2.COLOR_BGR2GRAY)

# Using And Operator to Identifying


Grey_2 = cv2.resize(Grey_2, (Grey_1.shape[1], Grey_1.shape[0]))
bit_and_opr = cv2.bitwise_and(Grey_1, Grey_2)

cv2.imshow("After Performing And Operation",bit_and_opr)
cv2.waitKey(0)
cv2.destroyAllWindows()