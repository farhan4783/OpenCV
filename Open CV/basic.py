import cv2 as cv # type: ignore

img = cv.imread('photos/park.jpg')

cv.imshow('cat', img)

# converting to grayscale

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray', gray)

#blur
blur = cv.GaussianBlur(img, (3,3), cv.BORDER_DEFAULT)
cv.imshow('blur', blur)

#edge cascade
# cany = cv.Canny

# dilating the image 

#eroding

#resize

resized = cv.resize(img, (500,500))
cv.imshow('resized', resized)


cv.waitKey(0)