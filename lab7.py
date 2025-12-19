import cv2
import pytesseract
import pandas as pd
import difflib

# -------------------------------------------------
# 1. Tesseract зам (PATH нэмсэн бол заавал биш)
# -------------------------------------------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -------------------------------------------------
# 2. Accuracy function (хатуу биш)
# -------------------------------------------------
def calculate_accuracy(pred, true):
    pred = pred.lower().replace(".", "").strip()
    true = true.lower().replace(".", "").strip()
    return difflib.SequenceMatcher(None, pred, true).ratio()

# -------------------------------------------------
# 3. Image preprocessing (ЭНГИЙН + НАЙДВАРТАЙ)
# -------------------------------------------------
def preprocess_image(img_path):
    img = cv2.imread(img_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Гар бичмэлд хамгийн найдвартай binary threshold
    _, thresh = cv2.threshold(
        gray,
        150,          # Хэрвээ бага байвал 140 / их байвал 160 туршиж болно
        255,
        cv2.THRESH_BINARY
    )

    return thresh

# -------------------------------------------------
# 4. Файлууд
# -------------------------------------------------
images = [
    "handwritten1.jpg",
    "handwritten2.jpg",
    "handwritten3.jpg"
]

results = []

# -------------------------------------------------
# 5. OCR + Evaluation
# -------------------------------------------------
for img_name in images:
    gt_file = img_name.replace(".jpg", ".txt")

    # Ground truth унших
    with open(gt_file, "r", encoding="utf-8") as f:
        ground_truth = f.read()

    processed = preprocess_image(img_name)

    # НЭГ МӨР текст гэж ойлгуулах
    custom_config = r"--oem 1 --psm 7"
    text = pytesseract.image_to_string(
        processed,
        config=custom_config,
        lang="eng"
    )

    acc = calculate_accuracy(text, ground_truth) * 100

    results.append({
        "Зураг": img_name,
        "Арга": "Binary Threshold + PSM 7",
        "Танилтын үр дүн": text.strip(),
        "Үнэн текст": ground_truth.strip(),
        "Нарийвчлал (%)": round(acc, 2)
    })

# -------------------------------------------------
# 6. Тайлан
# -------------------------------------------------
df = pd.DataFrame(results)

print("\n=== OCR ҮР ДҮНГИЙН ТАЙЛАН ===")
print(df)

df.to_csv("ocr_report.csv", index=False, encoding="utf-8-sig")
