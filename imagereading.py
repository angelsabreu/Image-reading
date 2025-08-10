import cv2
import os

# imread is used to read an image by passing the path of image as input

img = cv2.imread("cake.jpg", 0)

img2 = cv2.imread("Rocket.png", 1)
img2 = cv2.resize(img2, (0,0), fx=0.5, fy=0.5)
#(0,0), fx=0.5, fy=0.5)
# There are 3 parameters to read an image
#cv2.IMREAD_COLOR (1) => Specify to load the image in color
#cv2.IMREAD_GRAYSCALE (0) => Specify to load the image in grayscale / black & white 
#cv2.IMREAD_UNCHANGED (-1) => Specify to load the image unchanged

# imshow is used to show the loaded image in a new window with a title

dir = "C:/Users/angel/OneDrive/Desktop/Coding/opencv"
os.chdir(dir)
cv2.imwrite("Rocky.png", img2)

cv2.imshow("cake", img)
cv2.imshow("Rocket", img2)

#cv2.imshow("Resized", img1)
# To hold the window until the user presses a key on keyboard 

cv2.waitKey()

# delete / close the image window after the key pressed

cv2.destroyAllWindows()