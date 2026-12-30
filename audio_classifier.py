"""
# Seeti Alarm: cooker whistle counter (PR 3, Task B2)

**Use:** keep the laptop near the cooker. It counts whistles.
**Classes:** read from models/audio/labels.txt.
**Useful extension:** after TARGET whistles it beeps and flashes a red screen.
**Keys:** q = quit (click the window first).
**Model:** the TFLite export, which takes raw 44.1 kHz audio.
"""
import re
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import sounddevice as sd
import tensorflow as tf

TARGET = 3      # whistles before the alarm
GAP = 10        # minimum seconds between two whistles
LIMIT = 0.85    # minimum confidence
RATE = 44100

BASE = Path(__file__).parent / "models/audio"
interpreter = tf.lite.Interpreter(model_path=str(BASE / "soundclassifier_with_metadata.tflite"))
interpreter.allocate_tensors()
inp = interpreter.get_input_details()[0]
out = interpreter.get_output_details()[0]
size = int(inp["shape"][-1])

lines = (BASE / "labels.txt").read_text(encoding="utf-8").splitlines()
labels = [line.split(" ", 1)[1].strip() for line in lines if line.strip()]
matches = [i for i, n in enumerate(labels) if re.search("seet|siti|sity|whist|cooker", n, re.I)]
if not matches:
    sys.exit(f"No whistle class found in labels: {labels}")
whistle = matches[0]


def screen(text, color):
    img = np.full((300, 600, 3), color, dtype="uint8")
    cv2.putText(img, text, (30, 165), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 3)
    cv2.imshow("Seeti Alarm", img)
    return cv2.waitKey(1) & 0xFF


def beep():
    try:
        import winsound
        winsound.Beep(1000, 400)
    except ImportError:
        print("\a", end="", flush=True)


buffer = np.zeros(size, dtype="float32")
count, hits, quiet, last, ready = 0, 0, 0, 0.0, True

with sd.InputStream(samplerate=RATE, channels=1, dtype="float32") as stream:
    while count < TARGET:
        block, _ = stream.read(size // 2)  # half a second
        buffer = np.concatenate([buffer[len(block):], block[:, 0]])
        interpreter.set_tensor(inp["index"], buffer[np.newaxis])
        interpreter.invoke()
        scores = interpreter.get_tensor(out["index"])[0]
        best = int(np.argmax(scores))
        print(f"\r{labels[best]:<20} {scores[best]:.0%}  whistles: {count}/{TARGET}   ", end="", flush=True)

        if scores[whistle] >= LIMIT:
            hits, quiet = hits + 1, 0
            if hits >= 2 and ready and time.time() - last >= GAP:
                count, last, ready = count + 1, time.time(), False
        else:
            hits, quiet = 0, quiet + 1
            if quiet >= 3:
                ready = True

        if screen(f"Whistles: {count}/{TARGET}", (60, 40, 30)) == ord("q"):
            break

if count >= TARGET:
    print("\nTurn off the gas!")
    flash = 0
    while True:
        flash += 1
        if screen("TURN OFF THE GAS!", (0, 0, 220) if flash % 2 else (0, 0, 90)) == ord("q"):
            break
        beep()
        time.sleep(0.2)

cv2.destroyAllWindows()
