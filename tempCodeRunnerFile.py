import cv2 as cv
def rescale(img,scale=0.5):
    width=int(img.shape[1]*scale)
    height=int(img.shape[0]*scale)
    dimensions=(width,height)
    return cv.resize(img,dimensions,interpolation=cv.INTER_AREA)


img=cv.imread("photos/aditya.jpeg")
img_rescaled=rescale(img,0.5)
print("Original shape:", img.shape)
print("Rescaled shape:", img_rescaled.shape)
cv.imshow("aditya",img)
cv.imshow("Rescaled",img_rescaled)
cv.waitKey(0)#wait for infinite time
cv.destroyAllWindows()

