from ultralytics import YOLO

model = YOLO("yolov8n.pt") 

results = model.track(source="traffic.mp4", show=True)