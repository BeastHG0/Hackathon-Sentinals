import threading
import datetime
import base64
import os
import json

import cv2
import requests

import config


def _save_local_copy(frame, timestamp):
    """Optional local backup — only runs if config.SAVE_LOCAL_COPY is True."""
    os.makedirs(config.SCREENSHOT_FOLDER, exist_ok=True)
    filename = os.path.join(config.SCREENSHOT_FOLDER, f"{timestamp}.jpg")
    cv2.imwrite(filename, frame)
    print(f"[INFO] Local copy saved: {filename}")


def _do_upload(frame, head_count, timestamp):
    """Runs in a background thread so it never blocks the camera loop."""

    if not config.UPLOAD_URL:
        print("[INFO] Upload URL not configured.")
        return

    try:
        _, buffer = cv2.imencode(".jpg", frame)
        image_base64 = base64.b64encode(buffer).decode("utf-8")

        # CHANGED: align status string with website convention
        status = "OVERCROWD" if head_count > config.MAX_HEADS else "NORMAL"

        # ========== PAYLOAD FOR YOUR WEBSITE ==========
        # CHANGED: bus_id -> vehicle_id
        payload = {
            "vehicle_id": config.BUS_ID,
            "head_count": head_count,
            "status": status,
            "image_base64": image_base64,
            "timestamp": timestamp,
        }

        headers = {"Content-Type": "application/json"}
        if config.API_KEY:
            headers["x-api-key"] = config.API_KEY

        print(f"[UPLOAD] Sending to: {config.UPLOAD_URL}")
        print(f"[UPLOAD] Payload: head_count={head_count}, status={status}")

        response = requests.post(
            config.UPLOAD_URL,
            json=payload,
            headers=headers,
            timeout=config.UPLOAD_TIMEOUT,
        )

        print(f"[UPLOAD] Response: {response.status_code}")

        if response.status_code == 200:
            try:
                result = response.json()
                print(f"[UPLOAD] Server says: {result}")
            except:
                print(f"[UPLOAD] Response: {response.text[:200]}")
        else:
            print(f"[UPLOAD] Error: {response.text}")

    except requests.exceptions.Timeout:
        print("[UPLOAD ERROR] Timeout - server took too long")
    except requests.exceptions.ConnectionError:
        print("[UPLOAD ERROR] Connection error - can't reach server")
    except Exception as e:
        print(f"[UPLOAD ERROR] {e}")


def upload_event(frame, head_count):
    """
    Uploads the current frame straight from memory (no disk write) unless
    config.SAVE_LOCAL_COPY is True. Runs in a background thread so the
    camera loop / FPS is never blocked waiting on the network.
    """

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

    # frame.copy() so the background thread has its own snapshot,
    # unaffected by whatever the main loop draws next
    frame_copy = frame.copy()

    if config.SAVE_LOCAL_COPY:
        _save_local_copy(frame_copy, timestamp)

    threading.Thread(
        target=_do_upload,
        args=(frame_copy, head_count, timestamp),
        daemon=True,
    ).start()