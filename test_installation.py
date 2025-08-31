#!/usr/bin/env python3
"""
Test script to verify OpenCV installation and camera access
"""

def test_opencv_installation():
    """Test if OpenCV is properly installed"""
    try:
        import cv2
        print(f"✓ OpenCV version: {cv2.__version__}")
        return True
    except ImportError as e:
        print(f"✗ OpenCV import failed: {e}")
        return False

def test_numpy_installation():
    """Test if NumPy is properly installed"""
    try:
        import numpy as np
        print(f"✓ NumPy version: {np.__version__}")
        return True
    except ImportError as e:
        print(f"✗ NumPy import failed: {e}")
        return False

def test_camera_access():
    """Test if camera can be accessed"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        
        if cap.isOpened():
            print("✓ Camera access successful")
            # Get camera properties
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = cap.get(cv2.CAP_PROP_FPS)
            print(f"  Camera resolution: {width}x{height}")
            print(f"  Camera FPS: {fps}")
            
            # Try to capture a frame
            ret, frame = cap.read()
            if ret:
                print("✓ Frame capture successful")
                print(f"  Frame shape: {frame.shape}")
            else:
                print("✗ Frame capture failed")
            
            cap.release()
            return True
        else:
            print("✗ Camera access failed")
            return False
            
    except Exception as e:
        print(f"✗ Camera test error: {e}")
        return False

def main():
    print("=== OpenCV Camera Filter - Installation Test ===\n")
    
    # Test installations
    opencv_ok = test_opencv_installation()
    numpy_ok = test_numpy_installation()
    
    print()
    
    # Test camera access
    camera_ok = test_camera_access()
    
    print("\n=== Test Results ===")
    if opencv_ok and numpy_ok and camera_ok:
        print("✓ All tests passed! You can run the camera filter applications.")
        print("\nTo run the basic version:")
        print("  python opencv_camera_filter.py")
        print("\nTo run the advanced version:")
        print("  python advanced_camera_filters.py")
        print("\nOr simply double-click: run_camera_filter.bat")
    else:
        print("✗ Some tests failed. Please check the installation.")
        if not opencv_ok:
            print("  - Install OpenCV: pip install opencv-python")
        if not numpy_ok:
            print("  - Install NumPy: pip install numpy")
        if not camera_ok:
            print("  - Check camera permissions and connections")

if __name__ == "__main__":
    main()
