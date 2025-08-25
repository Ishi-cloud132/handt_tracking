import cv2
import time 
import numpy as np
wcam,hcam=1280,720
cap=cv2.VideoCapture(0)
cap.set(3,wcam)
cap.set(4,hcam)
ptime=0
while True:
    success,img=cap.read()
    ctime=time.time()
    fps=1/(ctime-ptime)
    ptime=ctime
   
    cv2.putText(img,str(int(fps)),(10,70),cv2.FONT_HERSHEY_PLAIN,3,(255,0,255),3)
    cv2.imshow("img",img)
    cv2.waitKey(1)
