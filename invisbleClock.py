import cv2
import numpy as np
import time

print(cv2.__version__)
bgVideo = cv2.VideoCapture(0)

time.sleep(2)
print(bgVideo)

count = 0
background = None

for i in range(60):
    ret, background = bgVideo.read()
    print(ret, background)
    
    if not ret:
        continue
background = np.flip(background, axis=1)

while bgVideo.isOpened():
    ret, frame = bgVideo.read()
    
    if not ret:
        break
    count += 1  
    frame = np.flip(frame, axis=1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowered1 = np.array([0, 120, 70])
    upperred1 = np.array([10, 255, 255])
    
    lowered2 = np.array([170, 120, 70])
    upperred2 = np.array([180, 255, 255])    
    
    mask1 = cv2.inRange(hsv,lowered1, upperred1)
    mask2 = cv2.inRange(hsv,lowered1, upperred1)
    
    mask = mask1 + mask2
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3,), np.uint8, iteration = 2))
    mask = cv2.dilate(mask, np.ones((3, 3,), np.uint8, iteration = 1))
    
    maskInverse = cv2.bitwise_not(mask)
    r1 = cv2.bitwise_and(background, background, mask = mask)
    r2 = cv2.bitwise_and(frame, frame, mask = maskInverse)
    
    finalOutput = cv2.addWeighted(r1, 1, r2, 1, 0)
    cv2.imshow("Invisible Clock", finalOutput)
    