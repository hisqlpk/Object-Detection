
import cv2 as cv
import numpy as np

cap = cv.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        print('Camera cant be accessed... Stream ending')
        break

    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    lower_yellow = np.array([20, 100, 100])
    upper_yellow = np.array([35, 255, 255])

    mask = cv.inRange(hsv, lower_yellow, upper_yellow)

    res = cv.bitwise_and(frame, frame, mask=mask)

    gray = cv.cvtColor(res, cv.COLOR_BGR2GRAY)

    contours, hierarchy = cv.findContours(
        gray, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE
    )

    for cnt in contours:

        if cv.contourArea(cnt) < 100:
            continue

        rect = cv.minAreaRect(cnt)
        box = cv.boxPoints(rect)
        box = np.intp(box)

        cv.drawContours(frame, [box], 0, (0, 0, 255), 5)

    cv.imshow('Video', frame)

    if cv.waitKey(1) == ord('k'):
        break

cap.release()
cv.destroyAllWindows()
