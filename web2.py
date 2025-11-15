import cv2
import numpy as np

cap = cv2.VideoCapture(0)

# Video save
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('test.mp4',fourcc,fps=20.0,frameSize=(640,480),isColor=False)

while True:
    
    ret,f = cap.read()
    g = cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    cv2.imshow('webcam',g)
    out.write(g)
    
    if cv2.waitKey(1) & 0xFF == ord('x'):
        break

out.release()
cap.release()
cv2.destroyAllWindows()