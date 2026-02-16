# ASCII Webcam 📷➡️📝

Transform your live webcam feed into mesmerizing ASCII art in real-time! This Python application converts video streams into text-based artwork that you can capture and save.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-purple.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

## 🎨 Features

- **Real-Time Conversion** - See yourself transformed into ASCII art instantly
- **Enhanced Image Processing** - Advanced algorithms for optimal clarity and contrast
- **Adjustable Detail** - Control ASCII resolution with simple keyboard shortcuts
- **Instant Capture** - Press 'c' to freeze and save your ASCII masterpiece
- **Dual Output** - Saves both visual PNG and raw TXT format
- **Optimized for Laptops** - Specially tuned for standard laptop webcams
- **Mirror Mode** - Natural selfie-style horizontal flip

## 🖼️ Demo
```
@@@@@@@@##########%%%%%%%%%*********+++++++=====-----:::::.........
@@@@######%%%%%%****+++===---:::.....
@@####%%%%**++==--::..
####%%**+==--:..
##%%*+=-:.
#%*=:.
%=.
```

## 📋 Requirements

- Python 3.7 or higher
- Webcam (built-in or external)

### Dependencies

- **OpenCV** (`opencv-python`) - Computer vision operations
- **Pillow** (`PIL`) - Image rendering
- **NumPy** - Array operations

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/adityasah2030/ASCII-webcam.git
cd ASCII-webcam
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install opencv-python pillow numpy
```

### 3. Run the Application
```bash
python ascii_webcam.py
```

## 🎮 Usage

### Keyboard Controls

| Key | Action |
|-----|--------|
| **`c`** | Capture current frame and save |
| **`r`** | Resume live feed after capture |
| **`+`** or **`=`** | Increase ASCII detail (more characters) |
| **`-`** or **`_`** | Decrease ASCII detail (fewer characters) |
| **`q`** | Quit application |

### Basic Workflow

1. **Launch** the application
```bash
   python ascii_webcam.py
```

2. **Position yourself** in front of the webcam

3. **Adjust detail** using `+` and `-` keys for optimal clarity

4. **Capture** your ASCII art by pressing `c`

5. **Find your files** in the same directory:
   - `ascii_capture_YYYYMMDD_HHMMSS.png` - Visual representation
   - `ascii_capture_YYYYMMDD_HHMMSS.txt` - Raw ASCII text

## 🛠️ How It Works

The application follows a sophisticated multi-step process:

### 1. Capture
Grabs live frames from your webcam at 640x480 resolution

### 2. Preprocessing
- Converts to grayscale
- Applies bilateral filtering (noise reduction)
- Uses CLAHE (Contrast Limited Adaptive Histogram Equalization)
- Sharpens edges for better detail

### 3. ASCII Mapping
Maps pixel brightness to ASCII characters:
```
@ # % * + = - : . (space)
↑                      ↑
Darkest           Lightest
```

### 4. Rendering
Creates a visual representation using monospace fonts for display

### 5. Output
Saves both image and text formats with timestamp

## 🎨 Customization

### Change ASCII Character Set

Edit line 23 in `ascii_webcam.py`:
```python
# For more detail (extended character set)
ASCII_CHARS = ['█', '▓', '▒', '░', '@', '#', '%', '*', '+', '=', '-', ':', '.', ' ']

# For simpler, cleaner look
ASCII_CHARS = ['@', '#', '*', '.', ' ']
```

### Adjust Default ASCII Width

Edit line 255:
```python
ascii_width = 160  # Change this value (60-240 recommended)
```

### Modify Camera Resolution

Edit lines 250-251:
```python
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)  # Width in pixels
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)  # Height in pixels
```

### Change Font Size

Edit line 268:
```python
ascii_image = create_ascii_image(ascii_art, font_size=10)  # Increase for larger text
```

## 🐛 Troubleshooting

### Camera Not Detected

**Issue:** `Error: Could not find any working webcam`

**Solutions:**
- Ensure no other application is using the webcam
- Check camera permissions in system settings
- Try changing the camera index in the code
- On Windows, ensure camera drivers are installed

### Low Quality ASCII Output

**Solutions:**
- Press `+` multiple times to increase detail
- Improve lighting in your environment
- Move closer to the camera
- Clean your webcam lens

### Application Crashes on Startup

**Solutions:**
- Verify all dependencies are installed: `pip list | grep -E "opencv|PIL|numpy"`
- Update packages: `pip install --upgrade opencv-python pillow numpy`
- Try running with administrator privileges

### Warnings About Camera Properties

**Note:** These warnings are harmless and don't affect functionality. The camera will still work correctly.

## 📁 Project Structure
```
ascii-webcam/
├── main.py                  # Main application
├── requirements.txt         # Python dependencies
├── README.md                # This file
├── LICENSE                  # MIT License
├── .gitignore               # Git ignore rules
└── ascii_capture_*.png      # Generated capture files (not tracked)
└── ascii_capture_*.txt      # Generated text files (not tracked)
```

## 🔧 Technical Details

### Image Processing Pipeline

1. **Bilateral Filter** - Reduces noise while preserving edges
2. **CLAHE** - Adaptive histogram equalization for better contrast
3. **Sharpening Kernel** - Enhances facial features and details
4. **Gaussian Blur** - Smooths harsh edges from sharpening

### Optimization Features

- **Aspect ratio correction** (0.55 factor for character height/width)
- **Mirror flip** for natural selfie view
- **DirectShow backend** (Windows) for better camera compatibility
- **Multi-platform font support** (Linux, Windows, macOS)

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Ideas for Enhancement

- [ ] Color ASCII art mode
- [ ] Video recording capability
- [ ] Web interface using Flask
- [ ] Real-time filters and effects
- [ ] GIF export functionality
- [ ] Multiple camera support
- [ ] Face detection auto-crop
- [ ] Social media sharing integration

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by classic ASCII art and text-based graphics
- Built with OpenCV, Pillow, and NumPy
- Special thanks to the open-source community

## 📧 Contact

**Aditya Sah** - [@adityasah2030](https://github.com/adityasah2030)

Project Link: [https://github.com/adityasah2030/ASCII-webcam](https://github.com/adityasah2030/ASCII-webcam)

---

<div align="center">

### ⭐ If you found this project helpful, please give it a star!

Made with ❤️ and Python

</div>
