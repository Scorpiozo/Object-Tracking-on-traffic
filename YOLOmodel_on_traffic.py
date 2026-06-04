from ultralytics import YOLO

model = YOLO("yolov8n.pt") 

results = model.track(source="C:/Users/Anandhita/OneDrive/Desktop/Internship(Prodian tech)/traffic.mp4", show=True)