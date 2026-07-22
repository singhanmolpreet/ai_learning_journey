import cv2

img = cv2.imread('image.jpg')

if img is not None:
    h,w,c = img.shape
    print(f'Height: {h}, Weight: {w}, Channel: {c}')
else: 
    print('Image not found')
    
