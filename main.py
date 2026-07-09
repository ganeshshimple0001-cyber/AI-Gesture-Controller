import cv2
import pyautogui
from cvzone.HandTrackingModule import HandDetector

# Fail-Safe बंद ठेवणे
pyautogui.FAILSAFE = False

# १. वेबकॅम सुरू करणे
cap = cv2.VideoCapture(0)

# २. हँड डिटेक्टर सेट करणे
detector = HandDetector(detectionCon=0.8, maxHands=1)

# स्क्रीनचा आकार मिळवणे
screen_width, screen_height = pyautogui.size()

print("प्रोग्राम सुरू झाला आहे... बंद करण्यासाठी 'q' दाबा.")

while True:
    success, img = cap.read()
    if not success:
        break
        
    img = cv2.flip(img, 1)
    
    # हात शोधणे
    hands, img = detector.findHands(img)
    
    if hands:
        hand = hands[0]
        lmList = hand["lmList"]
        
        if len(lmList) != 0:
            # पहिल्या बोटाचे टोक (पॉईंट ८) आणि अंगठ्याचे टोक (पॉईंट ४)
            x8, y8 = lmList[8][0], lmList[8][1]
            x4, y4 = lmList[4][0], lmList[4][1]
            
            # माऊस हलवणे
            cam_h, cam_w, _ = img.shape
            cx = int((x8 / cam_w) * screen_width)
            cy = int((y8 / cam_h) * screen_height)
            pyautogui.moveTo(cx, cy)
            
            # बोटांमधील अंतर मोजणे
            length, info, img = detector.findDistance((x4, y4), (x8, y8), img)
            
            # अंतर ५० पेक्षा कमी असल्यास क्लिक होणार (अंतर वाढवले आहे)
            if length < 50:
                # क्लिक झाल्यावर हातावर स्पष्ट दिसणारा मोठा हिरवा गोल येईल
                cv2.circle(img, (info[4], info[5]), 20, (0, 255, 0), cv2.FILLED)
                
                # नवीन आणि खात्रीशीर क्लिक पद्धत
                pyautogui.mouseDown()
                pyautogui.mouseUp()
                
                print("Click झाले!") # तुमच्या VS Code टर्मिनलमध्ये देखील मेसेज दिसेल
                pyautogui.sleep(0.3) # डबल क्लिक टाळण्यासाठी ब्रेक
            
    cv2.imshow("AI Gesture Controller", img)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()