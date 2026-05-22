# from ultralytics import YOLO

# model = YOLO("yolov8n.pt")

# model.train(
#     data="PPE-Detection-1/data.yaml",
#     epochs=50,
#     imgsz=640
# ) 

from ultralytics import YOLO

model = YOLO("runs/detect/train-2/weights/last.pt")

model.train(resume=True)