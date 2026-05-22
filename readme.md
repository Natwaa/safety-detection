# 🦺 Full PPE Detection System using YOLOv8

ระบบตรวจจับอุปกรณ์ป้องกันส่วนบุคคล (Personal Protective Equipment Detection)
โดยใช้เทคนิค Computer Vision และโมเดล YOLOv8 สำหรับตรวจสอบความปลอดภัยในการทำงานแบบ Real-time

โปรเจกต์นี้สามารถตรวจจับการสวมใส่อุปกรณ์ความปลอดภัยผ่านภาพ วิดีโอ หรือกล้อง Webcam/CCTV เพื่อช่วยเพิ่มความปลอดภัยในโรงงานอุตสาหกรรม โรงไฟฟ้า และไซต์ก่อสร้าง

---

# 🎯 Detectable Classes

ระบบสามารถตรวจจับได้ทั้งหมด 10 Classes

| Class | Description |
|---|---|
| boots | Safety Boots |
| gloves | Safety Gloves |
| goggles | Safety Goggles |
| helmet | Safety Helmet |
| vest | Safety Vest |
| no-boots | No Safety Boots |
| no-gloves | No Safety Gloves |
| no-goggles | No Safety Goggles |
| no-helmet | No Safety Helmet |
| no-vest | No Safety Vest |

---

# 📌 Features

✅ Real-time PPE Detection  
✅ Detect Missing PPE  
✅ YOLOv8 Object Detection  
✅ Webcam / Video Support  
✅ Bounding Box Visualization  
✅ Confidence Score Display  
✅ Custom Dataset Training  
✅ Resume Training Support  
✅ Roboflow Dataset Integration

---

# 🛠️ Technologies Used

| Technology | Description |
|---|---|
| Python | Main programming language |
| YOLOv8 | Object Detection Model |
| Ultralytics | YOLOv8 Framework |
| OpenCV | Image & Video Processing |
| Roboflow | Dataset Management |
| NumPy | Numerical Processing |

---

# 📂 Project Structure

```bash
safety-detection/
│
├── train/
│   ├── images/
│   └── labels/
│
├── valid/
│   ├── images/
│   └── labels/
│
├── test/
│   ├── images/
│   └── labels/
│
├── runs/
│   └── detect/
│
├── data.yaml
├── train.py
├── ppe_detect.py
├── PPE_Dataset.py
├── yolov8n.pt
├── README.dataset.txt
├── README.roboflow.txt
├── requirements.txt
└── README.md
