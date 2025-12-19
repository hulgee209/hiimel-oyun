from ultralytics import YOLO
import cv2
import os
from collections import Counter, defaultdict

# -----------------------------------
# SETTINGS
# -----------------------------------
MODEL_NAME = "yolov8n.pt"
INPUT_PATH = "test.mp4"      
CONF = 0.4
IMGSZ = 640                  # YOLO оролтын хэмжээ (CPU дээр хурдан болгоно)
DISPLAY_WIDTH = 960          # Дэлгэцэнд багтаах preview-ийн өргөн

TARGET_CLASSES = {"person", "car", "bus", "truck", "motorcycle", "bicycle"}

# -----------------------------------
# LOAD MODEL
# -----------------------------------
model = YOLO(MODEL_NAME)

# -----------------------------------
# HELPERS
# -----------------------------------
def is_video(path):
    ext = os.path.splitext(path)[1].lower()
    return ext in [".mp4", ".avi", ".mov", ".mkv", ".webm"]

def count_targets(result):
    counts = Counter()
    for box in result.boxes:
        cls_id = int(box.cls[0])
        name = result.names[cls_id]
        if name in TARGET_CLASSES:
            counts[name] += 1
    return counts

def overlay_counts(img, counts):
    y = 30
    for k in sorted(TARGET_CLASSES):
        v = counts.get(k, 0)
        if v > 0:
            cv2.putText(img, f"{k}: {v}", (10, y),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            y += 30
    return img

def resize_for_display(img, display_width=960):
    h, w = img.shape[:2]
    if w <= display_width:
        return img
    scale = display_width / w
    new_w = int(w * scale)
    new_h = int(h * scale)
    return cv2.resize(img, (new_w, new_h))

# -----------------------------------
# IMAGE MODE
# -----------------------------------
def run_image(path):
    results = model.predict(path, conf=CONF, imgsz=IMGSZ, verbose=False)
    r = results[0]
    counts = count_targets(r)

    annotated = r.plot()
    annotated = overlay_counts(annotated, counts)

    out_path = "output_image_detected.jpg"
    cv2.imwrite(out_path, annotated)

    print("\n=== IMAGE DETECTION ===")
    print("Input:", path)
    print("Counts:", dict(counts))
    print("✅ Saved:", out_path)

    preview = resize_for_display(annotated, DISPLAY_WIDTH)
    cv2.imshow("Image Detection (preview)", preview)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# -----------------------------------
# VIDEO MODE
# -----------------------------------
def run_video(path):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Видео олдсонгүй: {path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    out_path = "output_video_detected.mp4"
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(out_path, fourcc, fps, (w, h))

    frame_counts = []
    frame_id = 0

    # Window-оо resize хийх боломжтой болгоно
    cv2.namedWindow("Video Detection (preview)", cv2.WINDOW_NORMAL)

    print("\n⏳ Видео танилт эхэллээ (q дарж зогсооно)")

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame_id += 1

        results = model.predict(frame, conf=CONF, imgsz=IMGSZ, verbose=False)
        r = results[0]
        counts = count_targets(r)
        frame_counts.append(counts)

        annotated = r.plot()
        annotated = overlay_counts(annotated, counts)

        # ✅ Output файл (анхны хэмжээгээр хадгална)
        out.write(annotated)

        # ✅ Preview (дэлгэцэнд багтааж харуулна)
        preview = resize_for_display(annotated, DISPLAY_WIDTH)
        cv2.imshow("Video Detection (preview)", preview)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

    # Summary
    summary_max = Counter()
    summary_avg = defaultdict(float)

    if frame_counts:
        for c in frame_counts:
            for k, v in c.items():
                summary_max[k] = max(summary_max[k], v)

        total_frames = len(frame_counts)
        total_sum = Counter()
        for c in frame_counts:
            total_sum.update(c)

        for k in TARGET_CLASSES:
            summary_avg[k] = total_sum[k] / total_frames

    print("\n✅ Дууслаа!")
    print("✅ Saved:", out_path)

    print("\n=== SUMMARY (MAX per frame) ===")
    for k, v in summary_max.items():
        print(f"{k}: {v}")

    print("\n=== SUMMARY (AVG per frame) ===")
    for k in sorted(TARGET_CLASSES):
        print(f"{k}: {summary_avg[k]:.2f}")

# -----------------------------------
# MAIN
# -----------------------------------
if not os.path.exists(INPUT_PATH):
    raise FileNotFoundError(f"Файл олдсонгүй: {INPUT_PATH}")

if is_video(INPUT_PATH):
    run_video(INPUT_PATH)
else:
    run_image(INPUT_PATH)
