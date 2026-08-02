import cv2
import base64
import threading
import requests
import config

def _encode_small_jpeg(frame):
    h, w = frame.shape[:2]
    if w > config.UPLOAD_WIDTH:
        nh = int(h * (config.UPLOAD_WIDTH / w))
        frame = cv2.resize(frame, (config.UPLOAD_WIDTH, nh))
    ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, config.JPEG_QUALITY])
    if not ok:
        return ""
    return base64.b64encode(buf.tobytes()).decode("utf-8")

def _send(frame, head_count):
    payload = {
        "vehicle_id": config.VEHICLE_ID,
        "head_count": int(head_count),
        "status": "OVERCROWD" if head_count > config.MAX_HEADS else "NORMAL",
        "image_base64": _encode_small_jpeg(frame)
    }
    try:
        r = requests.post(config.WORKER_CAMERA_API, json=payload, timeout=config.UPLOAD_TIMEOUT)
        print(f"[UPLOAD] {r.status_code} heads={head_count} status={payload['status']}")
    except Exception as e:
        print("[UPLOAD ERROR]", e)

def upload_async(frame, head_count):
    threading.Thread(target=_send, args=(frame.copy(), head_count), daemon=True).start()