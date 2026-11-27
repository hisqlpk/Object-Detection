import cv2 as cv
from Video import VideoCapture
import config
RGB_CAMERA = VideoCapture.Camera()

class CDectector:
	def __init__(self, RGBframe):
		self.RGBframe = RGBframe
		self.HSVframe = cv.cvtColor(self.RGBframe, cv.COLOR_BGR2HSV)
	def createMask(self):
		self.mask = cv.inRange(self.HSVframe, config.LOWER_YELLOW, config.UPPER_YELLOW)
	def squarify(self):
		contours, hierarchy = cv.findContours(self.mask, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
		for cnt in contours:
			if cv.contourArea(cnt) < config.MAX_SIZE_OF_RECTANGLE:
				continue
			x,y,w,h = cv.boundingRect(cnt)
			cv.rectangle(self.RGBframe,(x,y),(x+w,y+h),(0,255,0),7)