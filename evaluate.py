import json

def load(fpath):
    with open(fpath) as f:
        return json.load(f)

def intersection_over_union(boxA, boxB):
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])
    interArea = max(0, xB - xA) * max(0, yB - yA)
    boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])
    iou = interArea / float(boxAArea + boxBArea - interArea + 1e-6)
    return iou

def main(gt_json, pred_json, iou_thr=0.5):
    gt = load(gt_json)
    pred = load(pred_json)
    # Add logic to match by image_id and count true positive detections by IOU
    print("Implement match & mAP computation as per your needs here.")

if __name__ == "__main__":
    import sys
    main(sys.argv[1], sys.argv[2])
