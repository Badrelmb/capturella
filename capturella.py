import cv2 as cv
import numpy as np
from datetime import datetime
import time

# ── Settings ──────────────────────────────────────────────
FOURCC      = cv.VideoWriter_fourcc(*'mp4v')
FPS         = 30.0
WINDOW_NAME = "Capturella"

# ── Filter helpers ─────────────────────────────────────────
def apply_filter(frame, mode):
    if mode == 0:                          # Original
        return frame
    elif mode == 1:                        # Grayscale
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        return cv.cvtColor(gray, cv.COLOR_GRAY2BGR)
    elif mode == 2:                        # High contrast / brightness
        return cv.convertScaleAbs(frame, alpha=1.5, beta=30)
    elif mode == 3:                        # Horizontal flip
        return cv.flip(frame, 1)
    elif mode == 4:                        # Sepia
        kernel = np.array([[0.272, 0.534, 0.131],
                            [0.349, 0.686, 0.168],
                            [0.393, 0.769, 0.189]])
        sepia = cv.transform(frame, kernel)
        return np.clip(sepia, 0, 255).astype(np.uint8)
    return frame

FILTER_NAMES = {0: "Original", 1: "Grayscale", 2: "High Contrast",
                3: "Flip", 4: "Sepia"}

# ── Overlay drawing ────────────────────────────────────────
def draw_overlay(frame, recording, filter_mode, fps_actual):
    h, w = frame.shape[:2]
    overlay = frame.copy()

    # Semi-transparent top bar
    cv.rectangle(overlay, (0, 0), (w, 48), (20, 20, 20), -1)
    cv.addWeighted(overlay, 0.55, frame, 0.45, 0, frame)

    # Title
    cv.putText(frame, "CAPTURELLA", (14, 30),
               cv.FONT_HERSHEY_DUPLEX, 0.75, (230, 230, 230), 1, cv.LINE_AA)

    # FPS counter
    fps_text = f"{fps_actual:.1f} fps"
    cv.putText(frame, fps_text, (w - 110, 30),
               cv.FONT_HERSHEY_SIMPLEX, 0.55, (180, 180, 180), 1, cv.LINE_AA)

    # Filter label (bottom-left)
    filter_label = f"Filter: {FILTER_NAMES[filter_mode]}"
    cv.putText(frame, filter_label, (12, h - 14),
               cv.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1, cv.LINE_AA)

    # ── Record indicator ──────────────────────────────────
    if recording:
        # Pulsing red circle (blink every 0.5 s)
        if int(time.time() * 2) % 2 == 0:
            cv.circle(frame, (w - 26, 26), 10, (0, 0, 220), -1)
            cv.circle(frame, (w - 26, 26), 10, (0, 0, 255),  2)
        # REC text
        cv.putText(frame, "REC", (w - 70, 31),
                   cv.FONT_HERSHEY_DUPLEX, 0.6, (0, 60, 255), 1, cv.LINE_AA)
        # Timestamp bottom-right
        ts = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
        cv.putText(frame, ts, (w - 220, h - 14),
                   cv.FONT_HERSHEY_SIMPLEX, 0.45, (100, 100, 255), 1, cv.LINE_AA)
    else:
        cv.putText(frame, "PREVIEW", (w - 90, 31),
                   cv.FONT_HERSHEY_SIMPLEX, 0.52, (120, 200, 120), 1, cv.LINE_AA)

    # Key hints (bottom centre)
    hint = "SPACE: rec/stop   F: filter   ESC: quit"
    tw = cv.getTextSize(hint, cv.FONT_HERSHEY_SIMPLEX, 0.38, 1)[0][0]
    cv.putText(frame, hint, ((w - tw) // 2, h - 14),
               cv.FONT_HERSHEY_SIMPLEX, 0.38, (160, 160, 160), 1, cv.LINE_AA)

    return frame

# ── Main ───────────────────────────────────────────────────
def main():
    cap = cv.VideoCapture(0)
    if not cap.isOpened():
        print("[ERROR] Cannot open camera.")
        return

    cam_w = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    cam_h = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    print(f"[INFO] Camera: {cam_w}x{cam_h} @ {FPS} fps")

    recording    = False
    writer       = None
    filter_mode  = 0          # 0-4 cycle
    fps_actual   = FPS
    prev_time    = time.time()

    cv.namedWindow(WINDOW_NAME, cv.WINDOW_NORMAL)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to grab frame.")
            break

        # ── FPS measurement ──────────────────────────────
        now = time.time()
        fps_actual = 1.0 / max(now - prev_time, 1e-9)
        prev_time  = now

        # ── Apply chosen filter ──────────────────────────
        filtered = apply_filter(frame, filter_mode)

        # ── Write to file if recording ───────────────────
        if recording and writer is not None:
            writer.write(filtered)

        # ── Draw HUD ─────────────────────────────────────
        display = draw_overlay(filtered.copy(), recording, filter_mode, fps_actual)
        cv.imshow(WINDOW_NAME, display)

        # ── Key handling ──────────────────────────────────
        key = cv.waitKey(1) & 0xFF

        if key == 27:                       # ESC → quit
            break

        elif key == ord(' '):               # SPACE → toggle record
            if not recording:
                filename = datetime.now().strftime("rec_%Y%m%d_%H%M%S.mp4")
                writer = cv.VideoWriter(filename, FOURCC, FPS, (cam_w, cam_h))
                recording = True
                print(f"[REC] Started  → {filename}")
            else:
                recording = False
                if writer:
                    writer.release()
                    writer = None
                print("[REC] Stopped.")

        elif key == ord('f') or key == ord('F'):   # F → cycle filter
            filter_mode = (filter_mode + 1) % len(FILTER_NAMES)
            print(f"[FILTER] {FILTER_NAMES[filter_mode]}")

    # ── Cleanup ───────────────────────────────────────────
    if writer:
        writer.release()
    cap.release()
    cv.destroyAllWindows()
    print("[INFO] Bye!")

if __name__ == "__main__":
    main()
