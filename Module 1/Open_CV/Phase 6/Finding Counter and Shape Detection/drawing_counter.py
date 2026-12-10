import cv2

image_path = input("Enter image path :")
image = cv2.imread(image_path)
if image is not None:
    print("Image sucessfully Uploaded")

# Grey scale the image 

    grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, thress = cv2.threshold(grey,200,255,cv2.THRESH_BINARY)

    # Applying counter and hierarchy

    counter, hierarchy = cv2.findContours(grey, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    ## Drawing counter over orignal image

    cv2.drawContours(grey, counter, -1,(255,0,0),3)

    # Displaying image

    cv2.imshow("Detected Counters",grey)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Could not load the image !!")