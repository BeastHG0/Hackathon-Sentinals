"""
Downloads the head detection model directly into the current folder
as 'head_model.pt' -- run this from your project folder
(C:\\Users\\Asus Tuf\\smart-bus-system\\python-client).
"""

from huggingface_hub import hf_hub_download
import shutil
import os

print("Downloading model...")
cached_path = hf_hub_download(
    repo_id="keremberke/yolov8s-nlf-head-detection",
    filename="best.pt"
)

target_path = os.path.join(os.getcwd(), "head_model.pt")
shutil.copy(cached_path, target_path)

print("Done! Model saved to:", target_path)