from ultralytics import YOLO
import cv2

# โหลดโมเดลที่ train เสร็จ
model = YOLO("runs/detect/train-2/weights/best.pt")

# เปิดกล้องโน้ตบุ๊ก
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # ตรวจจับ
    results = model(frame)

    # วาดกรอบ 
    annotated_frame = results[0].plot()

    # แสดงผล
    cv2.imshow("PPE Detection", annotated_frame)

    # กด q เพื่อออก
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()