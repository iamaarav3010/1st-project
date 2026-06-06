import cv2
##imread is used to read an image 
img=cv2.imread("pika.png",cv2.IMREAD_COLOR)
#3 parameter to read image-
#cv2.IMREAD_COLOR (1) - specifies to load the imae in color
#cv2.IMREAD_GRAYSCALE (0) -  Specifies to load image in balck and white
#cv2.IMREAD_UNCHANGED (-1)-  Scpecfies to load the image unchnaged

#imshow used to show image in new window with a title
cv2.imshow("Pikachu Image", img)

#watKey is used to hold the window unitl another key is pressed 
cv2.waitKey(0)

#delete or close the image after key is pressed
cv2.destroyAllWindows() 

