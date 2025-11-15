import cv2
import numpy as np


video_path = "test.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print(f"Error: could not open video file {video_path}")
    exit()


width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
print("width: ",width)
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print("height: ", height)
fps = int(cap.get(cv2.CAP_PROP_FPS))
print("fps: ", fps)
while True:
    ret,f = cap.read()
    
    if not ret:
        print('Video has ended here.')
        break
    cv2.imshow('video',f)
    
    if cv2.waitKey(1) & 0xFF == ord('x'):
        break
    
cap.release()

cv2.destroyAllWindows()