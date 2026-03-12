# Posture & Presence Monitoring System

A computer vision-based system to monitor workstation activity, tracking sitting, standing, presence, and absence in real-time.

## 🚀 Features
- **Real-time Monitoring**: YOLO-based person detection and MediaPipe posture classification.
- **State Tracking**: Automatically logs standing vs. sitting time and occupancy data.
- **Live Dashboard**: Streamlit interface with session history, analytics, and data export (CSV).
- **GPU Optimized**: Designed to run efficiently on NVIDIA GPUs (e.g., RTX 3090).
- **SQLite Storage**: Local, lightweight data persistence.

## 🛠️ Setup
1. **Environment**:
   ```bash
   conda create -n monitoring python=3.10
   conda activate monitoring
   pip install -r requirements.txt
   ```
2. **Models**:
   ```bash
   python download_models.py
   ```

## 🖥️ Usage
### 1. Run Monitoring (CLI)
Start tracking from a webcam:
```bash
python main.py --source webcam --device 0
```
Or from a video file:
```bash
python main.py --source video --path data/sample.mp4
```

### 2. View Dashboard
Launch the interactive dashboard:
```bash
streamlit run dashboard/app.py
```

## 📂 Project Structure
- `core/`: Pipeline, capture, detection, and posture classification logic.
- `dashboard/`: Streamlit web application.
- `storage/`: SQLite database management and data exporters.
- `config/`: YAML settings for thresholds, devices, and paths.
- `data/`: Default location for logs, database, and output videos.

## ⚙️ Configuration
Modify `config/settings.yaml` to adjust detection confidence, posture thresholds, or workstation IDs.
