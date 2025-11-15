import cv2
import numpy as np
img = cv2.imread('img/apple.png')


# Save the image

# img_c = img[100:300,200:500]
img_c = img[0:300,0:300]

# Save the image
cv2.imwrite('img/crop.png',img_c)

cv2.imshow("window",img_c)
cv2.waitKey(0)