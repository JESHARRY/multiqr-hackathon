# Example conversion script, customize this per your annotation source format
import json
import os

def convert(input_json, images_dir, label_out_dir):
    os.makedirs(label_out_dir, exist_ok=True)
    with open(input_json) as f:
        annotations = json.load(f)
    for item in annotations:
        image_id = item['image_id']
        lines = []
        for qr in item['qrs']:
            x_min, y_min, x_max, y_max = qr['bbox']
            # convert to YOLO-format (cx, cy, w, h; normalized)
            img_path = os.path.join(images_dir, image_id)
            # Assume you can load image shape here (cv2, PIL)
            # Write lines.append(f"0 {cx} {cy} {w} {h}")
        # Write lines to f"{label_out_dir}/{image_id.replace('.jpg', '.txt')}"
