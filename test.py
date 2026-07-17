from ultralytics import YOLO

model = YOLO(r"C:\Users\HP\Downloads\airplane.v1i.yolov11 (1)\runs\detect\train\weights\best.pt")

model.predict(
    source=r"C:\Users\HP\Downloads\airplane.v1i.yolov11 (1)\train\images\ca329c335bb90ba4_jpg.rf.1537267d407a2cd1d716a81f0fdd5ae3.jpg",
    save=True
)