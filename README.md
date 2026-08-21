# ASCII Webcam - Real-Time ASCII Art Converter

An elegant Python application that transforms your live webcam feed into mesmerizing ASCII art in real-time. Designed with optimized image processing for standard laptop webcams, allowing you to capture and save your ASCII masterpiece instantly.

---

## Overview

Traditional video processing often focuses on high fidelity, but ASCII Webcam takes a creative approach by converting video streams into text-based artwork.

The system uses advanced image processing techniques—including noise reduction, adaptive contrast enhancement, and edge sharpening—to ensure the generated ASCII art is clear and detailed. It maps pixel brightness to a carefully selected ASCII character set, optimizing the visual output for real-time display and capturing.

---

## Key Features

### 📸 Real-Time Conversion
- Instantaneous video-to-ASCII transformation
- High-performance rendering
- Smooth real-time display

### 🧠 Enhanced Image Processing
- Bilateral filtering for noise reduction
- CLAHE (Contrast Limited Adaptive Histogram Equalization)
- Edge sharpening for distinct subject features
- Aspect-ratio aware resizing (optimized for 16:9)

### 🎛️ Interactive Controls
- Adjustable detail levels (`+` / `-` keys)
- Instant capture functionality (`c` key)
- Resume live feed smoothly (`r` key)
- Natural selfie-style mirror mode

### 💾 Dual Output format
- Saves visual PNG representations
- Saves raw TXT format for direct text copying
- Automatic timestamping for captured files

---

## System Architecture

```text
                ┌─────────────────┐
                │  Webcam Input   │
                │     (Frame)     │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Preprocessing   │
                │ (Grayscale,     │
                │  Denoise, CLAHE)│
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Edge Sharpening &│
                │ Resizing        │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ ASCII Mapping   │
                │ (Brightness to  │
                │  Characters)    │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Rendering &     │
                │ Display         │
                └─────────────────┘
```

---

## Tech Stack

### Core
- Python 3.7+

### Computer Vision & Processing
- OpenCV (`opencv-python`)
- NumPy

### Image Rendering
- Pillow (`PIL`)

---

## Project Structure

```text
ascii-webcam/
│
├── src/
│   ├── config.py           # Configuration and ASCII char sets
│   ├── processor.py        # Image processing & rendering logic
│   └── main.py             # Main webcam loop & interaction
│
├── run.py                  # Application entry point
├── requirements.txt        # Dependencies
├── README.md               # Documentation
└── LICENSE                 # MIT License
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/AdityaSah2030/ascii-webcam.git
cd ascii-webcam
```

### Create Virtual Environment (Optional)

#### Linux / macOS
```bash
python -m venv .venv
source .venv/bin/activate
```

#### Windows
```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Run the Application

```bash
python run.py
```

### Keyboard Controls

| Key | Action |
|-----|--------|
| **`c`** | Capture current frame and save |
| **`r`** | Resume live feed after capture |
| **`+`** / **`=`** | Increase ASCII detail (more characters) |
| **`-`** / **`_`** | Decrease ASCII detail (fewer characters) |
| **`q`** | Quit application |

### Output Files
When you press `c`, the application automatically saves your files in the current directory:
- `ascii_capture_YYYYMMDD_HHMMSS.png` - Visual representation
- `ascii_capture_YYYYMMDD_HHMMSS.txt` - Raw ASCII text

---

## Example Output

```text
@@@@@@@@##########%%%%%%%%%*********+++++++=====-----:::::.........
@@@@######%%%%%%****+++===---:::.....
@@####%%%%**++==--::..
####%%**+==--:..
##%%*+=-:.
#%*=:.
%=.
```

---

## Customization

### Change ASCII Character Set
Edit `src/config.py` to modify the characters used for brightness mapping:
```python
# For more detail (extended character set)
ASCII_CHARS = ['█', '▓', '▒', '░', '@', '#', '%', '*', '+', '=', '-', ':', '.', ' ']

# For simpler, cleaner look
ASCII_CHARS = ['@', '#', '*', '.', ' ']
```

### Adjust Camera Resolution
Edit `src/main.py` (lines ~58-59):
```python
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
```

---

## Troubleshooting

### Camera Not Detected
- Ensure no other application is using the webcam.
- Check camera permissions in system settings.
- If using an external camera, it may be on a different index.

### Low Quality ASCII Output
- Press `+` multiple times to increase detail resolution.
- Improve ambient lighting in your environment.

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

### ⭐ If you found this project helpful, please consider giving it a star on GitHub!
