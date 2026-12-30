"""
# Note Dost: currency note classifier (PR 3, Task B1)

**Use:** show a note to the webcam and hold it still for 1 second.
**Classes:** read from models/image/labels.txt (note values and "No Note").
**Useful extension:** every counted note is added to a running total and
logged with a timestamp in output/notes_log.csv.
**Keys:** q = quit, s = save screenshot.
**Limit:** it does not detect fake notes.
"""
import csv
import time
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np
import tf_keras  # loads Teachable Machine .h5 files on new TensorFlow versions

BASE = Path(__file__).parent
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

model = tf_keras.models.load_model(str(BASE / "models/image/keras_model.h5"), compile=False)
lines = (BASE / "models/image/labels.txt").read_text(encoding="utf-8").splitlines()
labels = [line.split(" ", 1)[1].strip() for line in lines if line.strip()]

log_path = OUT / "notes_log.csv"
if not log_path.exists():
    log_path.write_text("time,note,total\n", encoding="utf-8")

cap = cv2.VideoCapture(1)
if not cap.isOpened():
    raise SystemExit("Webcam not found")

current, since, counted, total, saved = "", time.time(), "", 0, False

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)  # Teachable Machine webcam samples are mirrored

    # centre square crop, as Teachable Machine does
    h, w = frame.shape[:2]
    side = min(h, w)
    y, x = (h - side) // 2, (w - side) // 2
    view = frame[y:y + side, x:x + side].copy()

    img = cv2.resize(view, (224, 224))
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = img.astype("float32") / 127.5 - 1.0  # range [-1, 1]
    prediction = model.predict(img[np.newaxis], verbose=0)[0]
    idx = int(np.argmax(prediction))
    name, conf = labels[idx], float(prediction[idx])

    key_name = name if conf >= 0.9 else ""
    if key_name != current:
        current, since = key_name, time.time()
    elif key_name and key_name != counted and time.time() - since >= 1:
        counted = key_name
        if key_name.isdigit():
            total += int(key_name)
            with open(log_path, "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([datetime.now().isoformat(timespec="seconds"), key_name, total])
            saved = False

    cv2.rectangle(view, (0, 0), (side, 90), (40, 20, 30), -1)
    cv2.putText(view, f"{name}  {conf:.0%}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.rectangle(view, (10, 42), (10 + int((side - 20) * conf), 54), (80, 220, 120), -1)
    cv2.putText(view, f"Total: Rs {total}", (10, 82), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 215, 255), 2)

    if total and not saved:
        cv2.imwrite(str(OUT / "b1_image_result.jpg"), view)
        saved = True

    cv2.imshow("Note Dost", view)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord("s"):
        cv2.imwrite(str(OUT / "b1_image_result.jpg"), view)

cap.release()
cv2.destroyAllWindows()
