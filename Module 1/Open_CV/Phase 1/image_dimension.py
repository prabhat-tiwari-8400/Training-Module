import cv2
image = cv2.imread("python_image.png")
if image is not None:
    h,w,c = image.shape
    print(f"Image Loaded : \n Height :{h} \n Width :{w} \n Channel :{c}")
else:
    print("Could not load images")