import cv2 as cv # type: ignore
import numpy as np # type: ignore

blank = np.zeros((500,500,3), dtype='uint8')
cv.imshow('Blank', blank)

# img = cv.imread('photos/cat.jpg')
# cv.imshow('cat', img)

# # 1. paint the image a certain colour

# # blank[200:300, 300:400] = 0,0,255
# # cv.imshow('green', blank)

# #2 draw a rectangle

# cv.rectangle(blank, (0,0), (250,250), (0,255,0), thickness=2)
# cv.imshow('rectangle', blank)


# #3 draw a circle 
# cv.circle(blank, (blank.shape[1]//2, blank.shape[0]//2), 40, (0,0,255), thickness=-1)
# cv.imshow('circle', blank)

# #4. draw a line 

#5 how to write a text on an image 

cv.putText(blank, 'hello', (0,225), cv.FONT_HERSHEY_TRIPLEX, 1.0, (0,255,0), 2)

cv.imshow('text', blank)

cv.waitKey(0)