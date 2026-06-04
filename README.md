# Real-Time Object Tracking on Traffic Using YOLOv8

This repository contains a Python implementation for vehicle detection and object tracking in traffic video feeds using the state-of-the-art **YOLOv8 (You Only Look Once)** model by Ultralytics.

---

## 🚀 Features
* **Real-Time Tracking**: Automatically detects and assigns persistent tracking IDs to vehicles moving across the frame.
* **YOLOv8 Nano Model**: Utilizes the lightweight `yolov8n.pt` weights for optimal speed and performance.
* **Visual Display**: Renders a live bounding-box preview with object labels and confidence scores directly on the video screen.

---

## 🛠️ Prerequisites & Installation

Before running the script, make sure you have Python installed, then install the required dependencies:

```bash
pip install ultralytics opencv-python