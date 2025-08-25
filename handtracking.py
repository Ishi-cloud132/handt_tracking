import cv2
import mediapipe as mp
import time
wcam,hcam=1280,720
cap=cv2.VideoCapture(0)
cap.set(3,wcam)
cap.set(4,hcam)
mpHands = mp.solutions.hands
mpDraw = mp.solutions.drawing_utils
hands = mpHands.Hands()
while True:
    success,img=cap.read()
    imgRGB=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    results=hands.process(imgRGB)
    if results.multi_hand_landmarks:
        for handlms in results.multi_hand_landmarks:
            mpDraw.draw_landmarks(img,handlms,mpHands.HAND_CONNECTIONS)

            

        
     
    cv2.imshow("img",img)

    cv2.waitKey(1)