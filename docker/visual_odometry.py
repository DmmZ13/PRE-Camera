import pyzed.sl as sl
import cv2
zed = sl.Camera()
init = sl.InitParameters()
zed.open(init)

image_zed = sl.Mat()

if zed.grab() == sl.ERROR_CODE.SUCCESS:
    zed.retrieve_image(image_zed, sl.VIEW.VIEW_LEFT)
    image_ocv = image_zed.get_data()
    gray = cv2.cvtColor(image_ocv, cv2.COLOR_BGR2GRAY)
    cv2.imshow("ZED", gray)
    cv2.waitKey(0)
