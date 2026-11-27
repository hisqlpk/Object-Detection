from ColorDetection import ColorDetector
from Video import VideoCapture
import cv2 as cv

Camera = VideoCapture.Camera()


while True:
	Camera.start_video_capture()
	Detector = ColorDetector.CDectector(Camera.frame)

	Detector.createMask()

	Detector.squarify()
	cv.imshow('Video', Detector.RGBframe)
	if cv.waitKey(1) == 107:
		break