import cv2
import time
import base64
import requests
from ultralytics import YOLO

WORKER_CAMERA_API = "https://vehicle-dashboard.sishirneupane205.workers.dev/api/camera"
VEHICLE_ID = "bus_001"
WEBCAM_INDEX = 1
MODEL_PATH = "medium.pt"
MAX_HEAD_COUNT = 3

SEND_INTERVAL_SEC = 4.0
INFER_EVERY_N_FRAMES = 2

def encode_frame_to_base64(frame, quality=45, width=640):
    h, w = frame.shape[:2]
    if w > width:
        nh = int(h * (width / w))
        frame = cv2.resize(frame, (width, nh))
    ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, quality])
    if not ok:
        return ""
    return base64.b64encode(buf.tobytes()).decode("utf-8")

def main():
    model = YOLO(MODEL_PATH)
    cap = cv2.VideoCapture(WEBCAM_INDEX)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open webcam index {WEBCAM_INDEX}")

    # Lower capture resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 360)

    last_send = 0
    frame_idx = 0
    last_count, last_status = 0, "NORMAL"

    while True:
        ok, frame = cap.read()
        if not ok:
            time.sleep(0.05)
            continue

        frame_idx += 1

        # Only infer every Nth frame
        if frame_idx % INFER_EVERY_N_FRAMES == 0:
            small = cv2.resize(frame, (640, 360))
            results = model(small, imgsz=416, verbose=False)
            count = 0
            for r in results:
                if r.boxes is None:
                    continue
                for b in r.boxes:
                    cls = int(b.cls[0].item()) if b.cls is not None else -1
                    conf = float(b.conf[0].item()) if b.conf is not None else 0.0
                    if cls == 0 and conf >= 0.35:
                        count += 1
            last_count = count
            last_status = "OVERCROWD" if count > MAX_HEAD_COUNT else "NORMAL"

        color = (0, 0, 255) if last_status == "OVERCROWD" else (0, 255, 0)
        cv2.putText(frame, f"Heads: {last_count} | {last_status}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        cv2.imshow("Smart Bus AI Feed (Optimized)", frame)

        now = time.time()
        if now - last_send >= SEND_INTERVAL_SEC:
            last_send = now
            payload = {
                "vehicle_id": VEHICLE_ID,
                "head_count": int(last_count),
                "status": last_status,
                "image_base64": encode_frame_to_base64(frame, quality=40, width=480)
            }
            try:
                r = requests.post(WORKER_CAMERA_API, json=payload, timeout=8)
                print(f"[POST] {r.status_code} heads={last_count} status={last_status}")
            except Exception as e:
                print("[ERROR]", e)

        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()