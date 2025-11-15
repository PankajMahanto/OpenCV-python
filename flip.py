import cv2
import numpy as np
img = cv2.imread('img/apple.png')

print(img.shape)

# img_flip = cv2.flip(img,0) # 0 use means vertical flip hoy
# img_flip = cv2.flip(img,1) # 1 use means Horizantal flip hoy
img_flip = cv2.flip(img,-1) # -1 means both flip

cv2.imshow("window",img_flip)
cv2.waitKey(0)