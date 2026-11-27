import cv2 as cv


class Camera:
	def __init__(self):
		self.cap = cv.VideoCapture(0)

	def start_video_capture(self):
		self.ret, self.frame = self.cap.read()
		
