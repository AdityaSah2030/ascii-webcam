import cv2
import sys
from datetime import datetime
import os
from src.processor import process_frame_enhanced, create_ascii_image

# Suppress OpenCV warnings
os.environ['OPENCV_VIDEOIO_DEBUG'] = '0'
os.environ['OPENCV_LOG_LEVEL'] = 'ERROR'

# ====================================================================
# MAIN FUNCTION - CAMERA INITIALIZATION AND PROCESSING LOOP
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

if __name__ == "__main__":
    main()
