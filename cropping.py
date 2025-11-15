import cv2
import numpy as np
img = cv2.imread('img/apple.png')


# Cropping the image

# img_c = img[100:300,200:500]
img_c = img[0:300,0:300]




cv2.imshow("window",img_c)
cv2.waitKey(0)