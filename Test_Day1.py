import cv2
import numpy as np

img = cv2.imread('img/apple.png')
print(img.shape)

# color convert
# img_gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

# save image
# img_s = img[0:100,0:100]
# cv2.imwrite('new_i.png',img_s)

# image resize 
# img_re = cv2.resize(img,(252,252))
# if i does not know the actual size but i need half of the img 
# img_re = cv2.resize(img,(img.shape[0]//2,img.shape[1]//2))
# print(img_re.shape)


# color channel
# img_b = img[:,:,0]
# img_g = img[:,:,1]
# img_r = img[:,:,2]
# img_s = np.hstack((img_b,img_g,img_r))



# Flip 
img_v = cv2.flip(img,0) # vertical flip
img_h = cv2.flip(img,1) # horizantal flip
# original
cv2.imshow("Original",img)
# cv2.waitKey(0)
cv2.imshow("Flip Vertical",img_v)
cv2.imshow("Flip Horizan",img_h)
cv2.waitKey(0)