from roboflow import Roboflow

rf = Roboflow(api_key="YOUR_API_KEY_HERE")  # Replace with your actual API key

project = rf.workspace("natwaras-workspace").project("ppe-detection-qlq3d-ooyrk")

version = project.version(1)

dataset = version.download("yolov8") 