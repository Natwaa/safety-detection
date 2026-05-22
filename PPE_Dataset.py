from roboflow import Roboflow

rf = Roboflow(api_key="x4MGxrBP5W0pFdNcidD6")

project = rf.workspace("natwaras-workspace").project("ppe-detection-qlq3d-ooyrk")

version = project.version(1)

dataset = version.download("yolov8") 