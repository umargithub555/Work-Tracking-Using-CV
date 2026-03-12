"""
download_models.py — Downloads required MediaPipe model files.

MediaPipe 0.10.x+ uses the new Tasks API which requires .task model files.
Run once before starting the monitoring system:

    conda activate monitoring
    python download_models.py
"""

import os
import urllib.request
from pathlib import Path

MODELS_DIR = Path("models")
MODELS_DIR.mkdir(exist_ok=True)

MODELS = [
    {
        "name": "Pose Landmarker (Lite — fast, good for monitoring)",
        "url": "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task",
        "dest": MODELS_DIR / "pose_landmarker_lite.task",
    },
    {
        "name": "Pose Landmarker (Full — more accurate)",
        "url": "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/1/pose_landmarker_full.task",
        "dest": MODELS_DIR / "pose_landmarker_full.task",
    },
]


def download(url: str, dest: Path):
    print(f"  Downloading → {dest.name} ...", end=" ", flush=True)

    def progress(block_num, block_size, total_size):
        if total_size > 0:
            pct = min(block_num * block_size / total_size * 100, 100)
            print(f"\r  Downloading → {dest.name} ... {pct:.0f}%", end="", flush=True)

    urllib.request.urlretrieve(url, dest, reporthook=progress)
    size_mb = dest.stat().st_size / 1024 / 1024
    print(f"\r  ✅  {dest.name}  ({size_mb:.1f} MB)")


if __name__ == "__main__":
    print("\n📦  MediaPipe Model Downloader\n" + "=" * 40)
    for m in MODELS:
        if m["dest"].exists():
            size_mb = m["dest"].stat().st_size / 1024 / 1024
            print(f"  ⏩  {m['dest'].name} already exists ({size_mb:.1f} MB), skipping.")
        else:
            print(f"\n  {m['name']}")
            download(m["url"], m["dest"])

    print("\n✅  All models ready in ./models/")
    print("\nDefault model used by the system: pose_landmarker_lite.task")
    print("To use the full model, set  pose.model_path: models/pose_landmarker_full.task")
    print("  in config/settings.yaml\n")
