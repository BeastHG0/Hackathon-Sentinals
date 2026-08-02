import threading
import time

import cv2
from playsound import playsound

import config
from detector import HeadDetector
from alarm import AlarmManager
from cloud import upload_event

# ==========================
# Colors (BGR)
# ==========================
GREEN = (80, 220, 120)
RED = (60, 60, 235)
AMBER = (0, 165, 255)
WHITE = (245, 245, 245)
PANEL_BG = (28, 28, 30)


def play_alarm_sound():
    """Runs in a background thread so playing the sound never freezes frames."""
    try:
        playsound("alarm.wav")
    except Exception:
        print("[WARN] alarm.wav not found or failed to play")


def draw_panel(frame, head_count, status, color, fps, elapsed):
    """Draws the dashboard overlay in the top-left corner."""

    panel_w, panel_h = 340, 190
    overlay = frame.copy()
    cv2.rectangle(overlay, (10, 10), (10 + panel_w, 10 + panel_h), PANEL_BG, -1)
    frame[:] = cv2.addWeighted(overlay, 0.75, frame, 0.25, 0)

    cv2.rectangle(frame, (10, 10), (10 + panel_w, 10 + panel_h), color, 2)

    cv2.putText(frame, "AI BUS OVERCROWDING SYSTEM", (24, 38),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, WHITE, 2)

    rows = [
        (f"Heads     : {head_count}", color),
        (f"Capacity  : {config.MAX_HEADS}", WHITE),
        (f"Status    : {status}", color),
        (f"FPS       : {fps:.1f}", (0, 220, 255)),
    ]

    y = 72
    for text, c in rows:
        cv2.putText(frame, text, (24, y), cv2.FONT_HERSHEY_SIMPLEX, 0.62, c, 2)
        y += 30

    if status == "OVERCROWDED":
        remaining_alarm = max(0, config.ALARM_AFTER - elapsed)
        remaining_upload = max(0, config.UPLOAD_AFTER - elapsed)

        cv2.putText(frame, f"Alarm in  : {remaining_alarm:.1f}s", (24, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, AMBER, 2)
        y += 24
        cv2.putText(frame, f"Upload in : {remaining_upload:.1f}s", (24, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, AMBER, 2)

        cv2.putText(frame, "WARNING!", (frame.shape[1] - 260, 60),
                    cv2.FONT_HERSHEY_DUPLEX, 1.6, RED, 4)


def apply_overcrowded_tint(frame):
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, 0), (frame.shape[1], frame.shape[0]), RED, -1)
    return cv2.addWeighted(overlay, 0.15, frame, 0.85, 0)


def main():
    detector = HeadDetector()
    alarm = AlarmManager()

    cap = cv2.VideoCapture(config.CAMERA)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not cap.isOpened():
        print("Cannot open camera")
        return

    prev_time = time.time()
    print("AI Bus Monitoring Started... (press 'q' to quit)")
    print(f"Upload URL: {config.UPLOAD_URL}")
    print(f"Bus ID: {config.BUS_ID}")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame, head_count = detector.detect(frame)
            play_alarm, upload_image, elapsed = alarm.update(head_count)

            if play_alarm:
                print("🔔 ALARM! Overcrowded!")
                threading.Thread(target=play_alarm_sound, daemon=True).start()

            if upload_image:
                print(f"📸 Uploading snapshot (heads: {head_count})...")
                upload_event(frame, head_count)

            is_over = head_count > config.MAX_HEADS
            status = "OVERCROWDED" if is_over else "NORMAL"
            color = RED if is_over else GREEN

            if is_over:
                frame = apply_overcrowded_tint(frame)

            now = time.time()
            fps = 1 / (now - prev_time) if now != prev_time else 0.0
            prev_time = now

            draw_panel(frame, head_count, status, color, fps, elapsed)

            cv2.imshow("AI Bus Monitoring System", frame)

            if cv2.waitKey(1) == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()