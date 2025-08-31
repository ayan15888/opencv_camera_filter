import cv2
import numpy as np

class CameraFilters:
    def __init__(self):
        self.filters = {
            'original': self.no_filter,
            'black_white': self.black_white_filter,
            'sepia': self.sepia_filter,
            'blue_monochrome': self.blue_monochrome_filter,
            'green_monochrome': self.green_monochrome_filter,
            'red_monochrome': self.red_monochrome_filter,
            'inverted': self.inverted_filter,
            'cartoon': self.cartoon_filter,
            'edge_detection': self.edge_detection_filter
        }
        
    def no_filter(self, frame):
        """No filter applied"""
        return frame
    
    def black_white_filter(self, frame):
        """Convert to black and white"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    
    def sepia_filter(self, frame):
        """Apply sepia tone filter"""
        # Create sepia matrix
        sepia_matrix = np.array([
            [0.393, 0.769, 0.189],
            [0.349, 0.686, 0.168],
            [0.272, 0.534, 0.131]
        ])
        
        # Apply sepia transformation
        sepia_frame = cv2.transform(frame, sepia_matrix)
        
        # Clip values to valid range
        sepia_frame = np.clip(sepia_frame, 0, 255).astype(np.uint8)
        return sepia_frame
    
    def blue_monochrome_filter(self, frame):
        """Apply blue monochrome filter"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.applyColorMap(gray, cv2.COLORMAP_OCEAN)
    
    def green_monochrome_filter(self, frame):
        """Apply green monochrome filter"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.applyColorMap(gray, cv2.COLORMAP_VIRIDIS)
    
    def red_monochrome_filter(self, frame):
        """Apply red monochrome filter"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.applyColorMap(gray, cv2.COLORMAP_HOT)
    
    def inverted_filter(self, frame):
        """Invert the colors"""
        return cv2.bitwise_not(frame)
    
    def cartoon_filter(self, frame):
        """Apply cartoon effect"""
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Apply median blur
        gray_blur = cv2.medianBlur(gray, 5)
        
        # Detect edges
        edges = cv2.adaptiveThreshold(gray_blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        
        # Apply bilateral filter for cartoon effect
        color = cv2.bilateralFilter(frame, 9, 300, 300)
        
        # Combine edges with color
        cartoon = cv2.bitwise_and(color, cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR))
        return cartoon
    
    def edge_detection_filter(self, frame):
        """Apply edge detection filter"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

def main():
    # Initialize camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open camera")
        return
    
    # Initialize filters
    filter_applier = CameraFilters()
    current_filter = 'original'
    
    # Get filter names for display
    filter_names = list(filter_applier.filters.keys())
    
    print("=== Advanced Camera Filters ===")
    print("Available filters:")
    for i, filter_name in enumerate(filter_names):
        print(f"{i}: {filter_name.replace('_', ' ').title()}")
    
    print("\nControls:")
    print("- Press number keys (0-8) to switch filters")
    print("- Press 'q' to quit")
    print("- Press 'h' to show this help")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Can't receive frame")
            break
        
        # Apply current filter
        filtered_frame = filter_applier.filters[current_filter](frame)
        
        # Add filter name to frame
        cv2.putText(filtered_frame, f"Filter: {current_filter.replace('_', ' ').title()}", 
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Display frame
        cv2.imshow('Advanced Camera Filters', filtered_frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            break
        elif key == ord('h'):
            print("\nControls:")
            print("- Press number keys (0-8) to switch filters")
            print("- Press 'q' to quit")
            print("- Press 'h' to show this help")
        elif key >= ord('0') and key <= ord('8'):
            filter_index = key - ord('0')
            if filter_index < len(filter_names):
                current_filter = filter_names[filter_index]
                print(f"Applied: {current_filter.replace('_', ' ').title()}")
    
    cap.release()
    cv2.destroyAllWindows()
    print("Camera released and windows closed")

if __name__ == "__main__":
    main()
