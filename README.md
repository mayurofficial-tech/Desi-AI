<p align="center">
  <img src="assets/desi_header.svg" alt="Desi AI" width="100%" />
</p>

<p align="center">
  <a href="https://desi-ai.streamlit.app/"><b>🚀 &nbsp;OPEN LIVE APP</b></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://youtu.be/GbdYZMxhVgo"><b>🎥 &nbsp;WATCH VIDEO</b></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://github.com/mayurofficial-tech/Desi-AI"><b>💻 &nbsp;SOURCE CODE</b></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/Teachable_Machine-1A73E8?style=for-the-badge&logo=google&logoColor=white" />
</p>

---

## 🎬 NOW SHOWING

```text
╔══════════════════════════════════════════════════════════════╗
║                        D E S I   A I                         ║
║               PR 3 (Deep Learning) · Project B               ║
║                      Teachable Machine                       ║
╠══════════════════════════════════════════════════════════════╣
║   STARRING    Seeti Counter · AI Umpire · Note Dost          ║
║   MODELS      Trained in Google Teachable Machine            ║
║   DEPLOYED    Python + Streamlit                             ║
║   LANGUAGES   Hindi · English                                ║
║   DIRECTOR    Mayur Makwana                                  ║
╚══════════════════════════════════════════════════════════════╝
```

Three everyday AI helpers built with models trained in [Google Teachable Machine](https://teachablemachine.withgoogle.com/) and deployed with Python and Streamlit. The web app is available in **Hindi and English**.

---

## 🎭 THE CAST

<table>
<tr>
<td width="33%" valign="top" align="center">

### 🍲 Seeti Counter
**🎧 Audio**

Counts pressure cooker whistles and reminds you to turn off the gas

</td>
<td width="33%" valign="top" align="center">

### 🏏 AI Umpire
**🤸 Pose**

Reads cricket umpire signals and keeps the score

</td>
<td width="33%" valign="top" align="center">

### 💵 Note Dost
**📷 Image**

Recognises Indian currency notes and announces the value

</td>
</tr>
</table>

---

## 🧠 BEHIND THE SCENES (Models)

### 💵 Image: Note Dost

| | |
|---|---|
| **Classes** | 10, 100, 200, 500, no note |
| **Samples** | 10: 1177 · 100: 1143 · 200: 1047 · 500: 1141 |
| **Settings** | 80 epochs, batch size 16, learning rate 0.001 |
| **Export** | Keras (`models/image/keras_model.h5`) |

<p align="center"><img src="output/image.png" alt="Image training" width="85%" /></p>

### 🍲 Audio: Seeti Counter

| | |
|---|---|
| **Classes** | Seeti, Mixer, Baatein, Background Noise |
| **Samples** | Seeti: 29 · Mixer: 26 · Baatein: 20 · Background Noise: 34 |
| **Settings** | 50 epochs |
| **Export** | TensorFlow Lite (`models/audio/soundclassifier_with_metadata.tflite`), because audio projects do not offer a Keras export |

<p align="center"><img src="output/audio.png" alt="Audio training" width="85%" /></p>

### 🏏 Pose: AI Umpire

| | |
|---|---|
| **Classes** | out, six, four, wide, no ball, no action |
| **Samples** | out: 573 · six: 244 · no ball: 306 · wide: 315 · four: 247 |
| **Deployment** | TensorFlow.js in the browser, loaded from the [shareable model](https://teachablemachine.withgoogle.com/models/4wHXfS-RA/) |

<p align="center"><img src="output/pose.png" alt="Pose training" width="85%" /></p>

---

## 🏏 UMPIRE SIGNALS

| Signal | Score |
|:-:|:-:|
| ☝️ **Out** | 1 wicket |
| 6️⃣ **Six** | 6 runs |
| 4️⃣ **Four** | 4 runs |
| 🙆 **Wide / No ball** | 1 run |

> Hold a signal for **one second**, then return to the **neutral pose** before the next one. Manual score buttons are also available.

---

## 🛠️ HOW IT WORKS

Teachable Machine uses **transfer learning**. A pre-trained feature extractor stays frozen, and only a small classification head is trained on our own classes. This needs far less data and time than training a network from scratch.

```text
   Pre-trained feature extractor (frozen)
                  ↓
   Small classification head  ← trained on OUR classes
                  ↓
   Prediction
```

| Helper | Detail |
|---|---|
| 💵 **Image** | Frames are centre-cropped, resized to 224×224 and scaled to [-1, 1], matching the training input |
| 🍲 **Audio** | A background noise class stops the model from picking a sound when nothing important is happening |
| 🏏 **Pose** | PoseNet estimates body keypoints, and the classifier works on the pose information |

---

## 🗂️ PROJECT STRUCTURE

```text
🇮🇳 Desi-AI/
 ├─ 📄 app.py                 Streamlit app with all three helpers
 ├─ 📄 widgets.py             Browser code for camera, mic and animations
 ├─ 📄 umpire.py              AI Umpire as a standalone Streamlit app
 ├─ 📄 image_classifier.py    Note Dost with OpenCV; logs notes to CSV
 ├─ 📄 audio_classifier.py    Whistle counter with a red-screen alarm
 ├─ 📁 models/                Exported image and audio models
 ├─ 📁 output/                Training screenshots and results
 ├─ 📁 assets/                desi_header.svg (README header)
 └─ 📄 requirements.txt
```

---

## ⚙️ SETUP

```bash
git clone https://github.com/mayurofficial-tech/Desi-AI.git
cd Desi-AI
python -m pip install -r requirements.txt
```

## ▶️ RUN

| Command | What it does |
|---|---|
| `python -m streamlit run app.py` | All three helpers |
| `python -m streamlit run umpire.py` | Umpire only |
| `python image_classifier.py` | Note Dost · `q` = quit, `s` = screenshot |
| `python audio_classifier.py` | Whistle counter · `q` = quit |

> The web app needs **internet access, a camera and a microphone**.

---

## ⚠️ LIMITATIONS

> [!WARNING]
> - Note Dost **cannot detect fake notes** and was not trained on ₹20 or ₹50.
> - Predictions can change with lighting, background and noise.
> - **Do not rely only on the whistle counter while cooking.**

---

## 🧰 TOOLS

`Python` · `Streamlit` · `TensorFlow` · `TensorFlow.js` · `OpenCV` · `sounddevice` · `Google Teachable Machine`

---

<p align="center">
  <b>✍️ Mayur Makwana</b> · <a href="https://github.com/mayurofficial-tech">GitHub</a><br>
  <sub>Desi AI · PR 3 · Deep Learning · Teachable Machine</sub>
</p>
