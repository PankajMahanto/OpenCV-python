

import cv2
import numpy as np

# Read on images

img = np.zeros((512,512,3))

# Rectangle
cv2.rectangle(img,pt1=(200,200),pt2=(300,300),color=(255,0,0),thickness=3)

# Circle
cv2.circle(img,center=(100,100),radius=50,color=(0,255,0),thickness=3)
# Line
cv2.line(img,pt1=(0,0),pt2=(512,512),color=(0,0,255),thickness=3)

# Text 
cv2.putText(img,text="Hello",org=(100,100),fontFace=7,fontScale=4.5, color=(255,255,0),thickness=3)


cv2.imshow("window",img)
cv2.waitKey(0)