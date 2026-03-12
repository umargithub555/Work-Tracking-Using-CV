"""
main.py — Entry point for the Posture & Presence Monitoring System
"""

import argparse
import logging
import sys
from pathlib import Path

# Ensure data dir exists for log file before logging starts
Path("data").mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("data/monitor.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger(__name__)

BANNER = r"""
╔══════════════════════════════════════════════════╗
║    🪑  Posture & Presence Monitoring System      ║
║        Standing | Sitting | Presence | Absence   ║
╚══════════════════════════════════════════════════╝
"""


def parse_args():
    p = argparse.ArgumentParser(
        description="Posture & Presence Monitoring System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --source video --path data/sample.mp4
  python main.py --source webcam --device 0
  python main.py --source rtsp --rtsp rtsp://192.168.1.10:554/stream
  streamlit run dashboard/app.py
        """,
    )
    p.add_argument("--config", default="config/settings.yaml",
                   help="Path to settings.yaml")
    p.add_argument("--source", choices=["video", "webcam", "rtsp"],
                   help="Override input source type")
    p.add_argument("--path",   help="Path to video file")
    p.add_argument("--device", type=int, help="Webcam device index")
    p.add_argument("--rtsp",   help="RTSP stream URL")
    p.add_argument("--no-window", action="store_true",
                   help="Disable live preview window")
    p.add_argument("--save-video", action="store_true",
                   help="Save annotated output video")
    p.add_argument("--workstation", default=None,
                   help="Override workstation ID")
    return p.parse_args()


def apply_overrides(cfg: dict, args) -> dict:
    """Apply CLI overrides on top of loaded YAML config."""
    if args.source:
        cfg["source"]["type"] = args.source
    if args.path:
        cfg["source"]["path"] = args.path
    if args.device is not None:
        cfg["source"]["webcam_id"] = args.device
    if args.rtsp:
        cfg["source"]["rtsp_url"] = args.rtsp
    if args.no_window:
        cfg["output"]["show_window"] = False
    if args.save_video:
        cfg["output"]["save_video"] = True
    if args.workstation:
        cfg["workstation"]["id"] = args.workstation
    return cfg


def main():
    print(BANNER)
    args = parse_args()

    import yaml
    from core.pipeline import Pipeline

    with open(args.config) as f:
        cfg = yaml.safe_load(f)

    cfg = apply_overrides(cfg, args)

    src = cfg["source"]
    src_desc = (
        src.get("path") or
        src.get("rtsp_url") or
        f"cam:{src.get('webcam_id', 0)}"
    )
    logger.info(f"Source     : {cfg['source']['type']} — {src_desc}")
    logger.info(f"Workstation: {cfg['workstation']['id']}")
    logger.info(f"GPU device : {cfg['detection']['device']}  |  FP16: {cfg['detection']['half']}")
    logger.info(f"Frame skip : every {cfg['source']['frame_skip']} frame(s)")

    pipeline = Pipeline(args.config)
    # Patch config after construction if overrides applied (some fields differ)
    pipeline.cfg            = cfg
    pipeline.workstation_id = cfg["workstation"]["id"]
    pipeline.show_window    = cfg["output"].get("show_window", True)
    pipeline.save_video     = cfg["output"].get("save_video", False)

    from core.capture import FrameCapture
    pipeline.capture = FrameCapture(cfg["source"])

    pipeline.run()


if __name__ == "__main__":
    main()
