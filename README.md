# 🎥 Capturella

> A lightweight webcam video recorder built with OpenCV — preview, record, and apply live filters in real time.

---

## Features

### Core

| Feature             | Details                                                  |
| ------------------- | -------------------------------------------------------- |
| 📷 Live preview     | Streams webcam feed via `cv2.VideoCapture`               |
| 💾 Video recording  | Saves to `.mp4` using `cv2.VideoWriter` (MP4V codec)     |
| ⏺ REC indicator     | Pulsing red circle + **REC** label shown while recording |
| ⌨️ Keyboard control | `SPACE` to start/stop recording, `ESC` to quit           |

### Extra (bonus)

| Feature              | Details                                                                                   |
| -------------------- | ----------------------------------------------------------------------------------------- |
| 🎨 Live filters      | Press `F` to cycle through 5 filters: Original → Grayscale → High Contrast → Flip → Sepia |
| ⏱ FPS counter        | Real-time frames-per-second displayed on the HUD                                          |
| 🕒 Timestamp overlay | Current date & time stamped on screen during recording                                    |
| 📁 Auto filename     | Output files are named automatically, e.g. `rec_20260316_153042.mp4`                      |

---

## Controls

| Key     | Action                 |
| ------- | ---------------------- |
| `SPACE` | Start / Stop recording |
| `F`     | Cycle through filters  |
| `ESC`   | Quit                   |

---

## Requirements

```
Python 3.8+
opencv-python
numpy
```

Install with:

```bash
pip install opencv-python numpy
```

---

## Usage

```bash
python capturella.py
```

Recorded files are saved in the current directory as `rec_YYYYMMDD_HHMMSS.mp4`.

---

## Screenshot

![App Screenshot](screenshot1.png)

---

## Filters

| Mode          | Effect                              |
| ------------- | ----------------------------------- |
| Original      | No filter                           |
| Grayscale     | Black & white                       |
| High Contrast | `alpha=1.5, beta=30` contrast boost |
| Flip          | Horizontal mirror                   |
| Sepia         | Warm sepia tone via color matrix    |
