import cv2

img = cv2.imread('image.jpg')

if img is not None:
    resized = cv2.resize(img, (300,200))
    
    cv2.imshow('Resized: ', resized)
    cv2.imshow('Original: ', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
else:
    print('Image not found')
    