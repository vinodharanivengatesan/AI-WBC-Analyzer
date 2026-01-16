# Exploratory / future-scope YOLOv8 detection code

from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model("data/images/sample.jpg", show=True)

print("Image-based WBC detection done")