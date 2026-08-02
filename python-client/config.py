# ==============================
# AI SETTINGS
# ==============================

MODEL_PATH = "yolov8n.pt"  # auto-downloads on first run, no manual steps needed

# Camera source:
#   0 = Laptop/PC built-in webcam
#   1 = First external camera (e.g. DroidCam virtual camera, USB cam)
#   2 = Second external camera, etc.
#   "http://<ip>:<port>/video" = IP Webcam / DroidCam over WiFi
CAMERA = 1

MAX_HEADS = 3

CONFIDENCE = 0.35

IMAGE_SIZE = 960

DEVICE = 0

# ==============================
# TIMER SETTINGS
# ==============================

ALARM_AFTER = 5      # seconds of continuous overcrowding before alarm sounds

UPLOAD_AFTER = 10     # seconds between periodic snapshot uploads

# ==============================
# FILES
# ==============================

SAVE_LOCAL_COPY = False

SCREENSHOT_FOLDER = "screenshots"

# ==============================
# CLOUD - UPDATED FOR YOUR WEBSITE
# ==============================

UPLOAD_URL = "https://bus.sishirneupane.com.np/api/camera"

API_KEY = ""

BUS_ID = "bus_001"

UPLOAD_TIMEOUT = 15   # seconds