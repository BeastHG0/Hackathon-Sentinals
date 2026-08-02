from collections import deque

import cv2
from ultralytics import YOLO

import config


class HeadDetector:
    """
    Runs YOLO PERSON detection on a frame and smooths the count over time.

    NOTE: Despite the class name (kept for compatibility with main.py),
    this now counts whole people (COCO class 0 = "person") instead of
    heads only. Specialized head-detection models struggled badly on
    dense, tilted, real-world crowd footage -- general person detection
    (trained on 118k COCO images) is far more reliable for counting,
    at the cost of boxes being drawn around the whole body instead of
    just the head.
    """

    PERSON_CLASS_ID = 0  # COCO class 0 = "person"

    def __init__(self):
        self.model = YOLO(config.MODEL_PATH)
        self.history = deque(maxlen=10)  # last 10 frame counts, for smoothing

    def detect(self, frame):
        results = self.model(
            frame,
            device=config.DEVICE,
            imgsz=config.IMAGE_SIZE,
            conf=config.CONFIDENCE,
            classes=[self.PERSON_CLASS_ID],  # only detect people, ignore everything else
            verbose=False,
        )

        head_count = 0

        for result in results:
            if result.boxes is None:
                continue

            for box in result.boxes:
                head_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = float(box.conf[0])

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    f"{confidence:.2f}",
                    (x1, y1 - 8),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2,
                )

        self.history.append(head_count)
        smooth_count = round(sum(self.history) / len(self.history))

        return frame, smooth_count