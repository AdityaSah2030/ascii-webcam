import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from src.config import ASCII_CHARS

# ====================================================================
# IMAGE PROCESSING FUNCTIONS
# ====================================================================

def resize_image(image, new_width=100):
    """
    Resize image maintaining aspect ratio for ASCII conversion.
    Optimized for 16:9 laptop webcam aspect ratio.
    """
    height, width = image.shape
    aspect_ratio = height / width
    # 0.55 factor adjusts for character height vs width ratio
    new_height = int(aspect_ratio * new_width * 0.55)
    resized_image = cv2.resize(image, (new_width, new_height))
    return resized_image

def grayscale_to_ascii(image):
    """
    Convert grayscale image pixels to ASCII characters.
    Maps pixel brightness (0-255) to ASCII character set.
    """
    pixels = image.flatten()
    ascii_chars = []
    
    # Map each pixel to an ASCII character based on brightness
    for pixel in pixels:
        # Ensure pixel value is within valid range and map to ASCII character
        index = min(int(pixel) * len(ASCII_CHARS) // 256, len(ASCII_CHARS) - 1)
        ascii_chars.append(ASCII_CHARS[index])
    
    ascii_str = ''.join(ascii_chars)
    
    # Split ASCII string into rows based on image width
    img_width = image.shape[1]
    ascii_str_len = len(ascii_str)
    ascii_img = '\n'.join([ascii_str[i:i + img_width] for i in range(0, ascii_str_len, img_width)])
    
    return ascii_img

def process_frame_enhanced(frame, width=120):
    """
    Enhanced processing optimized for laptop webcam.
    Includes noise reduction, sharpening, and contrast enhancement.
    """
    # Convert from BGR to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Step 1: Reduce noise with bilateral filter (smooths while preserving edges)
    denoised = cv2.bilateralFilter(gray, 9, 75, 75)
    
    # Step 2: Apply CLAHE for better contrast in varying lighting conditions
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(denoised)
    
    # Step 3: Sharpen to enhance subject details
    kernel = np.array([[-1,-1,-1],
                       [-1, 9,-1],
                       [-1,-1,-1]])
    sharpened = cv2.filter2D(enhanced, -1, kernel)
    
    # Step 4: Slight Gaussian blur to smooth harsh edges from sharpening
    smoothed = cv2.GaussianBlur(sharpened, (3, 3), 0)
    
    # Resize image for ASCII conversion
    resized = resize_image(smoothed, new_width=width)
    
    # Convert to ASCII characters
    ascii_art = grayscale_to_ascii(resized)
    
    return ascii_art

def create_ascii_image(ascii_text, font_size=7):
    """
    Convert ASCII text to a visual image for display.
    Renders ASCII characters using monospace font.
    """
    lines = ascii_text.split('\n')
    
    # Try to load monospace font for best ASCII display
    font = None
    font_paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",  # Linux
        "C:\\Windows\\Fonts\\consola.ttf",  # Windows
        "/System/Library/Fonts/Monaco.dfont",  # macOS
    ]
    
    for font_path in font_paths:
        try:
            font = ImageFont.truetype(font_path, font_size)
            break
        except:
            continue
    
    if font is None:
        font = ImageFont.load_default()
    
    # Calculate image dimensions based on text content
    line_height = font_size + 2
    max_width = max(len(line) for line in lines) * (font_size // 2 + 2)
    img_height = len(lines) * line_height
    
    # Create black background image
    img = Image.new('RGB', (max_width, img_height), color='black')
    draw = ImageDraw.Draw(img)
    
    # Draw ASCII text line by line in bright white for maximum contrast
    y = 0
    for line in lines:
        draw.text((0, y), line, fill='white', font=font)
        y += line_height
    
    # Convert PIL image to NumPy array for OpenCV
    return np.array(img)
