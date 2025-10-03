from ultralytics import YOLO

def main():
    # Please set correct yaml path if yours is not in root!
    model = YOLO('yolov8n.pt')  # Use YOLOv8 Nano; change if you want S/M/L
    model.train(
        data='src/dataset/yolov8_config.yaml',  # Point to your yaml config
        epochs=50,
        imgsz=640,
        batch=8
    )

if __name__ == "__main__":
    main()
