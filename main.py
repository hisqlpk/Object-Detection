from ColorDetection import ColorDetector
from Video import VideoCapture
import os
import cv2 as cv

Camera = VideoCapture.Camera()


while True:
	Camera.start_video_capture()
	if Camera.ret == False:
                os.system('clear')
                print('Camera was not found. Make sure you have enabled camera permissions.')
                break
	Detector = ColorDetector.CDectector(Camera.frame)

	Detector.createMask()

	Detector.squarify()
	cv.imshow('Video', Detector.RGBframe)
	if cv.waitKey(1) == 107:
		break

Camera.cap.release()
cv.destroyAllWindows()
