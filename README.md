# OpenCV Camera Filter Project

A simple Python application that captures video from your camera and applies real-time filters including black and white and monochromatic effects.

## Features

- **Real-time camera capture**: Uses your computer's default camera
- **Black and White filter**: Converts video to grayscale
- **Monochromatic filter**: Applies colored monochrome effects
- **Interactive controls**: Switch between filters using keyboard shortcuts

## Requirements

- Python 3.7 or higher
- Webcam/camera
- Windows 10/11 (tested on Windows)

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Alternative manual installation:**
   ```bash
   pip install opencv-python numpy
   ```

## Usage

1. **Run the application:**
   ```bash
   python opencv_camera_filter.py
   ```

2. **Controls:**
   - Press `b` to apply Black and White filter
   - Press `m` to apply Monochromatic filter
   - Press `o` to show original (no filter)
   - Press `q` to quit the application

## How it works

- **Black and White filter**: Converts the frame to grayscale using `cv2.cvtColor()`
- **Monochromatic filter**: Applies color maps to grayscale frames for artistic effects
- **Real-time processing**: Processes each frame from the camera in real-time

## Troubleshooting

- **Camera not found**: Make sure your camera is connected and not being used by another application
- **Permission denied**: Ensure the application has permission to access your camera
- **Import errors**: Make sure OpenCV is properly installed with `pip install opencv-python`

## Dependencies

- `opencv-python`: Computer vision library for camera capture and image processing
- `numpy`: Numerical computing library for array operations

## License

This project is open source and available under the MIT License.
