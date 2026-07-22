import cv2

img = cv2.imread('image.jpg')

if img is not None:
    print('Image found')   
    cv2.imshow('my image', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else: 
    print('Image not found')
    
