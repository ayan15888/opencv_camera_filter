import cv2
import numpy as np

def apply_black_white_filter(frame):
    """
    Apply black and white filter to the frame
    """
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Convert back to BGR for display (3 channels)
    black_white = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    
    return black_white

def apply_monochromatic_filter(frame, color='blue'):
    """
    Apply monochromatic filter with specified color
    """
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Create a colored version
    if color == 'blue':
        monochrome = cv2.applyColorMap(gray, cv2.COLORMAP_OCEAN)
    elif color == 'green':
        monochrome = cv2.applyColorMap(gray, cv2.COLORMAP_VIRIDIS)
    elif color == 'red':
        monochrome = cv2.applyColorMap(gray, cv2.COLORMAP_HOT)
    else:
        monochrome = cv2.applyColorMap(gray, cv2.COLORMAP_PLASMA)
    
    return monochrome

def main():
    # Initialize camera (0 is usually the default camera)
    cap = cv2.VideoCapture(0)
    
    # Check if camera opened successfully
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    print("Camera opened successfully!")
    print("Press 'b' for black and white filter")
    print("Press 'm' for monochromatic filter")
    print("Press 'o' for original")
    print("Press 'q' to quit")
    
    current_filter = 'original'
    
    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()
        
        # If frame is read correctly ret is True
        if not ret:
            print("Error: Can't receive frame")
            break
        
        # Apply filter based on current selection
        if current_filter == 'black_white':
            filtered_frame = apply_black_white_filter(frame)
        elif current_filter == 'monochromatic':
            filtered_frame = apply_monochromatic_filter(frame, 'blue')
        else:
            filtered_frame = frame
        
        # Display the frame
        cv2.imshow('Camera Filter', filtered_frame)
        
        # Wait for key press
        key = cv2.waitKey(1) & 0xFF
        
        # Handle key presses
        if key == ord('q'):
            break
        elif key == ord('b'):
            current_filter = 'black_white'
            print("Applied: Black and White filter")
        elif key == ord('m'):
            current_filter = 'monochromatic'
            print("Applied: Monochromatic filter")
        elif key == ord('o'):
            current_filter = 'original'
            print("Applied: Original (no filter)")
    
    # Release everything when job is finished
    cap.release()
    cv2.destroyAllWindows()
    print("Camera released and windows closed")

if __name__ == "__main__":
    main()
