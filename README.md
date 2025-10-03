# Multi-QR Medicine Hackathon Submission

## Requirements
- Python 3.9 or later

## Quick Start

1. Install dependencies:
    ```
    pip install -r requirements.txt
    ```

2. Convert/prepare data (if needed):
    ```
    python src/dataset/convert_annotations.py ...
    ```

3. Train the model:
    ```
    python train.py
    ```

4. Run inference:
    ```
    python infer.py --input data/demo_images/ --output outputs/submission_detection_1.json
    ```

## Output Format
See `outputs/submission_detection_1.json`
