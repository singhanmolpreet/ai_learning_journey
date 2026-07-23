import cv2

cam = cv2.VideoCapture(0)    

# 0 → Default webcam
# 1 → Second webcam (external camera, USB webcam, virtual camera, etc.)
# "video.mp4" → Opens a video file instead of a webcam


while True:
    ret, frame = cam.read()     # ret = True/False
    
    if not ret:
        print('Could not read image')
        break
    cv2.imshow('Webcam Feed: ', frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        print('Quitting')
        break
    
cam.release()
cv2.destroyAllWindows() 
    