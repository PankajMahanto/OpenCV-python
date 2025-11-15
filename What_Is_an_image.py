'''
What is an image?
---------------

'''
import cv2
import numpy as np

# Read image
img = cv2.imread("img/apple.png")

# print(img) 
# print(type(img))
print(img.shape)
cv2.imshow("Window",img)
cv2.waitKey(0)