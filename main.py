#!/usr/bin/env python3
# ====================================================================
# ASCII WEBCAM - REAL-TIME ASCII ART CONVERTER
# ====================================================================
# This system converts live webcam feed to ASCII art in real-time
# Optimized for standard laptop webcams with horizontal orientation
# Captures and saves ASCII frames as both image and text files
# ====================================================================

# Import required libraries
import cv2                  # OpenCV for computer vision operations
import numpy as np         # NumPy for numerical operations and array handling
from PIL import Image, ImageDraw, ImageFont  # PIL for text rendering
import sys                 # System module for exit operations
from datetime import datetime  # DateTime for timestamp generation
import os  # For suppressing warnings

# Suppress OpenCV warnings
os.environ['OPENCV_VIDEOIO_DEBUG'] = '0'
os.environ['OPENCV_LOG_LEVEL'] = 'ERROR'

# ====================================================================
# CONFIGURATION SETTINGS
# ====================================================================

# Optimized ASCII character set for laptop webcam clarity
# Carefully selected characters for best contrast on standard displays
ASCII_CHARS = ['@', '#', '%', '*', '+', '=', '-', ':', '.', ' ']

# ====================================================================
# STEP 1: IMAGE PROCESSING FUNCTIONS
# ====================================================================

def resize_image(image, new_width=100):
    """
    Resize image maintaining aspect ratio for ASCII conversion.
    Optimized for 16:9 laptop webcam aspect ratio.
    
    Args:
        image: Grayscale input image
        new_width: Target width in ASCII characters (default: 100)
        
    Returns:
        Resized image optimized for ASCII conversion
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
    
    Args:
        image: Grayscale image array
        
    Returns:
        String containing ASCII art representation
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
    
    Args:
        frame: BGR color frame from webcam
        width: ASCII width in characters (default: 120)
        
    Returns:
        ASCII art string with enhanced clarity and subject focus
    """
    # Convert from BGR to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Step 1: Reduce noise with bilateral filter (smooths while preserving edges)
    denoised = cv2.bilateralFilter(gray, 9, 75, 75)
    
    # Step 2: Apply CLAHE for better contrast in varying lighting conditions
    # This is crucial for laptop webcams which often have auto-exposure issues
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    enhanced = clahe.apply(denoised)
    
    # Step 3: Sharpen to enhance subject details
    # Optimized kernel for facial features common in webcam use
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
    Font size optimized for laptop displays (typically 1920x1080 or 1366x768).
    
    Args:
        ascii_text: ASCII art string
        font_size: Font size for rendering (default: 7, optimized for laptops)
        
    Returns:
        NumPy array containing the rendered ASCII image
    """
    lines = ascii_text.split('\n')
    
    # Try to load monospace font for best ASCII display
    # Multiple fallback options for different operating systems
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

# ====================================================================
# STEP 2: MAIN FUNCTION - CAMERA INITIALIZATION AND PROCESSING LOOP
# ====================================================================

def main():
    """
    Main function to run ASCII webcam system.
    Handles camera initialization, real-time conversion, and user interaction.
    """
    print("=" * 60)
    print("ASCII WEBCAM - Optimized for Laptop Webcams")
    print("=" * 60)
    print("\nControls:")
    print("  'c' - Capture current frame")
    print("  'r' - Resume live feed")
    print("  '+' - Increase detail")
    print("  '-' - Decrease detail")
    print("  'q' - Quit")
    print("=" * 60)
    
    # ====================================================================
    # CAMERA DETECTION AND INITIALIZATION
    # ====================================================================
    
    print("\n[1/3] Searching for available cameras...")
    
    # Try cameras 1 through 5 (skipping 0 as requested)
    cap = None
    working_camera_index = None
    
    for camera_index in range(1, 6):  # Try cameras 1, 2, 3, 4, 5
        print(f"   Trying camera {camera_index}...", end=" ")
        test_cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)  # Use DirectShow on Windows for better compatibility
        
        if test_cap.isOpened():
            # Test if camera can actually capture frames
            ret, test_frame = test_cap.read()
            if ret and test_frame is not None:
                print(f"✓ Working!")
                working_camera_index = camera_index
                cap = test_cap  # Keep this capture object
                break  # STOP searching - we found a working camera
            else:
                print(f"✗ Cannot read frames")
                test_cap.release()
        else:
            print(f"✗ Not available")
    
    # Exit if no working camera found
    if cap is None or working_camera_index is None:
        print("\n❌ Error: Could not find any working webcam (tried cameras 1-5)")
        print("   Please check:")
        print("   - Camera is not being used by another application")
        print("   - Camera permissions are enabled")
        print("   - Camera drivers are installed")
        sys.exit(1)
    
    print(f"\n[2/3] ✓ Successfully using camera {working_camera_index}")
    
    # Set optimal resolution for laptop webcams (720p is standard)
    # Most laptop webcams support 1280x720 or 640x480
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # Lower resolution to avoid warnings
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    # ====================================================================
    # PROCESSING LOOP VARIABLES
    # ====================================================================
    
    # Optimized width for horizontal laptop webcam (16:9 aspect ratio)
    ascii_width = 160           # Balanced for detail and performance
    captured_frame = None       # Stores captured ASCII image
    show_captured = False       # Flag to show captured frame or live feed
    
    print(f"[3/3] ASCII Webcam is now running!")
    print(f"      Resolution: 640x480")
    print(f"      ASCII Width: {ascii_width} characters")
    print("=" * 60 + "\n")
    
    # ====================================================================
    # MAIN PROCESSING LOOP
    # ====================================================================
    
    while True:
        if not show_captured:
            # Capture frame from webcam
            ret, frame = cap.read()
            
            if not ret:
                print("⚠ Warning: Can't receive frame from camera")
                break
            
            # Flip frame horizontally for mirror effect (natural for selfie view)
            frame = cv2.flip(frame, 1)
            
            # Convert frame to ASCII art using enhanced processing
            ascii_art = process_frame_enhanced(frame, width=ascii_width)
            
            # Create visual representation of ASCII art
            ascii_image = create_ascii_image(ascii_art, font_size=7)
            
            # Display both original and ASCII versions
            cv2.imshow('Original Webcam', frame)
            cv2.imshow('ASCII Webcam', ascii_image)
        else:
            # Display captured frame (frozen)
            cv2.imshow('ASCII Webcam', captured_frame)
        
        # ====================================================================
        # KEYBOARD INPUT HANDLING
        # ====================================================================
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q') or key == ord('Q'):
            # Quit application
            print("\n" + "=" * 60)
            print("Shutting down ASCII webcam...")
            break
            
        elif key == ord('c') or key == ord('C'):
            # Capture current ASCII frame
            print("📸 Frame captured!")
            captured_frame = ascii_image.copy()
            show_captured = True
            
            # Generate unique timestamp for filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Save ASCII image as PNG
            png_filename = f'ascii_capture_{timestamp}.png'
            cv2.imwrite(png_filename, captured_frame)
            
            # Save ASCII text as TXT file
            txt_filename = f'ascii_capture_{timestamp}.txt'
            with open(txt_filename, 'w', encoding='utf-8') as f:
                f.write(ascii_art)
            
            print(f"   ✓ Saved as {png_filename}")
            print(f"   ✓ Saved as {txt_filename}")
            
        elif key == ord('r') or key == ord('R'):
            # Resume live feed after capture
            show_captured = False
            print("▶ Resuming live feed...")
            
        elif key == ord('+') or key == ord('='):
            # Increase ASCII detail (more characters = more detail)
            ascii_width = min(ascii_width + 10, 240)
            print(f"📊 ASCII Width: {ascii_width} characters (↑ more detail)")
            
        elif key == ord('-') or key == ord('_'):
            # Decrease ASCII detail (fewer characters = less detail)
            ascii_width = max(ascii_width - 10, 60)
            print(f"📊 ASCII Width: {ascii_width} characters (↓ less detail)")
    
    # ====================================================================
    # CLEANUP
    # ====================================================================
    
    # Release camera and close windows
    cap.release()
    cv2.destroyAllWindows()
    print("✓ ASCII Webcam closed successfully")
    print("=" * 60)

# ====================================================================
# PROGRAM ENTRY POINT
# ====================================================================

if __name__ == "__main__":
    main()

# ====================================================================
# OUTPUT FILES EXAMPLE
# ====================================================================
"""
When you press 'c', the system saves:

1. ascii_capture_YYYYMMDD_HHMMSS.png - Visual ASCII art image
2. ascii_capture_YYYYMMDD_HHMMSS.txt - Raw ASCII text file

Example ASCII output (optimized for laptop horizontal view):
@@@@@@@@##########%%%%%%%%%*********+++++++=====-----:::::.........          
@@@@######%%%%%%****+++===---:::.....                                        
@@####%%%%**++==--::..                                                       
"""