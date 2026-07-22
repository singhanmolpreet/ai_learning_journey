# Take file name from User, convert it to Gray, then ask user where to save image or show image

import cv2
import os

img_path = input('Enter Image Path: ')

if os.path.exists(img_path):
    img = cv2.imread(img_path)
    if img is not None:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        choice = input('Save image or show image: ')
        if choice=='save':
            save_path = input('Enter save path with extension: ')
            save = cv2.imwrite(save_path, gray)
            if save is not None:
                print('File Saved')
            else:
                print('File not saved')
        elif choice=='show':
            cv2.imshow('Image: ', gray)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    else:
        print('Could not load image')
else:
    print('Path does not exist')