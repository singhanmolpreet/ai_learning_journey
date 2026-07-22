import cv2

img = cv2.imread('image.jpg')

if img is None:
    print('Image not found')
else: 
    print('image found')
    
