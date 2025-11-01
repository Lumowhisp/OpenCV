import cv2 as cv
def video_scale(frame ,scale=0.2):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimensions=(width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)
capture=cv.VideoCapture("videos/dog.mp4")
while True:
    isTrue,frame=capture.read()
    frame_resized=video_scale(frame)
    cv.imshow('video',frame)
    cv.imshow('video rescale',frame_resized)
    if cv.waitKey(20)&0xFF==ord('s'):
        break
capture.release()
cv.destroyAllWindows()
