import cv2
from cvzone.HandTrackingModule import HandDetector




cap = cv2.VideoCapture(1)
detector = HandDetector(maxHands = 1, detectionCon = 0.7)

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img, flipType=True)
    if hands:
        fingers = detector.fingersUp(hands[0])
        print(fingers)
       
    cv2.imshow("Image", img)
    cv2.waitKey(1)
