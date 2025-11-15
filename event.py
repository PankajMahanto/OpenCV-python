import cv2
import numpy as np

img = np.zeros((512,512,3))
img = cv2.imread('img/apple.png')


def draw(event,x,y,flags,params):
    # print(event) 
    # if event == 1:
    #     print("mouse click")
    # elif event == 4:
    #     print("mouse click back")
    # else:
    #     print("mouse move")
    if event == 1:
        cv2.circle(img,center=(x,y),radius=60,color=(0,0,255),thickness=-1)
        
    """
    #! three event: 
      0 = mouse move, 
      1 = mouse click 
      and 4= when mouse back after the click
      """

cv2.namedWindow(winname="window")
cv2.setMouseCallback("window",draw)


while True:
    
    cv2.imshow("window",img)
    
    # waitKey(1) wait for 1 ms section
    # 0xFF == ord ('x') which value pass just press this value
    # automatically closed the window
    
    if cv2.waitKey(1) & 0xFF == ord('x'):
        break

cv2.destroyAllWindows()        