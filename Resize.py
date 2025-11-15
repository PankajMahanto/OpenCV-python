import cv2
import numpy as np
img = cv2.imread('img/apple.png')

print(img.shape)

# Resize of the image
# img_resize = cv2.resize(img,(256,256))


# find half of the dimension of the image if do not know the size of the images
img_resize = cv2.resize(img,(img.shape[1]//2,img.shape[0]//2))



cv2.imshow("window",img_resize)
print(img_resize.shape)
cv2.waitKey(0)