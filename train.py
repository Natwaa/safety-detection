from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="PPE-Detection-1/data.yaml",
    epochs=50,
    imgsz=640
) 

# #  หรือถ้าอยากเริ่มจากโมเดลที่ train ไปแล้ว ให้ใช้คำสั่งนี้แทน
# from ultralytics import YOLO

# model = YOLO("runs/detect/train-2/weights/last.pt")

# model.train(resume=True)