import cv2

img = cv2.imread('image.jpg')

if img is not None:
    h,w,c = img.shape
    print(f'Height: {h}, Weight: {w}, Channel: {c}')
    p1 = (10,1000)
    p2 = (700,1000)
    img_line = cv2.line(img, p1,p2, color=(0,0,0))
    cv2.imshow(img_line)
else: 
    print('Image not found')
    
