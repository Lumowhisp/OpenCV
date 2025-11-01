import cv2 as cv
#READING IMAGE
img=cv.imread("photos/aditya5.jpeg")
cv.imshow("aditya",img)#shows img or video in windows
cv.waitKey(0)
cv.destroyAllWindows()

#READING VIDEO
# capture=cv.VideoCapture("videos/dog.mp4")
# while True:
#     isTrue,frame=capture.read()
#     cv.imshow('video',frame)
#     if cv.waitKey(20)&0xFF==ord('s'):
#         break
# capture.release()
# cv.destroyAllWindows()
