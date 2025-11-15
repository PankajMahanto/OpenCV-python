import cv2
import numpy as np

img = cv2.imread('img/apple.png')

# color convert
# img_gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

# Color channel
# img_b = img[:,:,0]
# img_g = img[:,:,1]
# img_r = img[:,:,2]
# img_s = np.hstack((img_b,img_g,img_r))

# Cropping img
# img_crop =  img[0:300,0:300]

# Flipping img
# img_h = cv2.flip(img,0)
# img_v = cv2.flip(img,1)
# img_both = cv2.flip(img,-1)

# Img resize
# img_re = cv2.resize(img,(200,200))
# img_re = cv2.resize(img,(img.shape[0]//2,img.shape[1]//2))
# print("original img shape: ",np.array(img_re.shape[0])*2,",", np.array(img_re.shape[1]*2),",", img_re.shape[2])

# Save img
# cv2.imwrite("save.png",img)

cv2.imshow("Original",img)
# cv2.imshow("Resize",img_re)
cv2.waitKey(0)