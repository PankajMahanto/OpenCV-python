import cv2 
import numpy as np


cap = cv2.VideoCapture(0)

"""
Crop a image from webcam?
f = 0
ix = -1
iy = -1
counter = 0

def draw(event,x,y,flags,params):
    global f,ix,iy,frame,counter
    if event == 1:
        f=1
        ix=x
        iy=y
    elif event == 0:
        if f==1:
            # cv2.rectangle(img,pt1=(ix,iy),pt2=(x,y),color=(0,0,255),thickness=2)
            pass
    elif event == 4:
        f=0
        cv2.rectangle(frame,pt1=(ix,iy),pt2=(x,y),color=(0,0,255),thickness=2)
        
        # handle both side top to bottom 
        # and bottom to top
        x1,x2 = sorted([ix,x])
        y1,y2 = sorted([iy,y])
        img_copy = frame.copy()
        c_img =img_copy[y1:y2,x1:x2]
        
        if c_img.size>0:
            filename = f"crop{counter}.png"
            
            # show the current crop img 
            cv2.imshow('crop Window',c_img)
            cv2.waitKey(1)
            
            cv2.imwrite(filename,c_img) 
            counter+=1
            print(f"Save {filename}")
        else:
            print("Selection was too samll, crop not saved")
            frame = img_copy.copy()       
        

cv2.namedWindow(winname='webcam')
cv2.setMouseCallback('webcam',draw)
"""

while True:
    
    ret,frame = cap.read()
    print(ret)
    cv2.imshow('webcam',frame)
    if cv2.waitKey(1) & 0xFF == ord('x'):
        break

cap.release()
cv2.destroyAllWindows()