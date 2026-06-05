from ultralytics import YOLO

# load base model
model = YOLO("yolov8n.pt")

# train with correct path
model.train(
    data="NEU Surface Defect Dataset.v1i.yolov8/data.yaml",
    epochs=30,
    imgsz=640
)