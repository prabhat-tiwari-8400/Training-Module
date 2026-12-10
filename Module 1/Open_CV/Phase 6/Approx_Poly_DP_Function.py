import cv2
image_path = input("Enter image path")
image = cv2.imread(image_path)

if image is not None:
    print("Sucessfully image uploaded")

    for contour in contours:
        approx = cv2.approxPolyDP(contour, 0.01*cv2.arcLength,(contour),True)
        corner = len(approx)
        if corner == 3:
            shape_name = "Triangle"
        elif corner ==4:
            shape_name = "Rectangle"
        elif corner == 5:
            shape_name = "Pentagon"
        else:
            shape_name = "Unknown"
        cv2.drawContours(image [approx],-1,(0,255,0),2)
        x = approx.ravel()[0]
        y = approx.ravel()[1] -10
        cv2.putText(image,shape_name,(x,y),cv2.FONT_HERSHEY_COMPLEX, fontScale= 4)

    cv2.imshow("Detected Image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("COuld not upload the image")