import cv2
import numpy as np

img = cv2.imread('img/apple.png')

# img_gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
# cv2.imshow("Window",img_gray)

# img[Width:Height:channel]
# img[:,:,0] = 0 # Blue
# img[:,:,1] = 0  # Green 
# img[:,:,2] = 0  # Red
img_b = img[:,:,0]
img_g = img[:,:,1]
img_r = img[:,:,2]

new_img = np.hstack((img_b,img_g,img_r))
# new_img = np.hstack((img,img_gray))

cv2.imshow("window",new_img)
cv2.waitKey(0)
