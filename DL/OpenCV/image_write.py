import cv2

img = cv2.imread('image.jpg')

if img is not None:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    success = cv2.imwrite('gray_image.jpg',gray)
    if success:
        print('File Saved Successfully')
    else:
        print('File not saved')
else: 
    print('Image not found')
    
