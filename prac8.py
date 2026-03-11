from ultralytics import YOLO
model=YOLO("yolov8n.pt")
r=model("groups.jpg")
r[0].show()
