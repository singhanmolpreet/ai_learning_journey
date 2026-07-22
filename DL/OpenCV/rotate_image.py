import cv2

img = cv2.imread('image.jpg')

if img is not None:
    h,w,c = img.shape
    centre = (w//2,h//2)
    
    M = cv2.getRotationMatrix2D(centre, 180, 1.0)
    rotated = cv2.warpAffine(img, M, (w,h))
    
    cv2.imshow('Rotated: ', rotated)
    cv2.imshow('Original: ', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
else:
    print('Image not found')
    