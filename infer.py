import os
import glob
import json
from ultralytics import YOLO
import cv2

def run_inference(input_folder, output_json):
    model = YOLO('runs/detect/train/weights/best.pt')  # Use best weights after training
    image_paths = glob.glob(os.path.join(input_folder, "*.jpg")) + \
                  glob.glob(os.path.join(input_folder, "*.png"))
    results = []

    for path in sorted(image_paths):
        img = cv2.imread(path)
        output = model.predict(source=img, save=False, conf=0.25)
        boxes = output[0].boxes  # All detections
        qrs = []
        for b in boxes:
            coords = [float(v) for v in b.xyxy[0].tolist()]  # [x_min, y_min, x_max, y_max]
            qrs.append({"bbox": coords})
        results.append({"image_id": os.path.basename(path), "qrs": qrs})

    with open(output_json, "w") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=str, required=True, help="Input images folder")
    parser.add_argument("--output", type=str, required=True, help="Output JSON")
    args = parser.parse_args()
    run_inference(args.input, args.output)
