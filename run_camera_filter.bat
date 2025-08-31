@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting Camera Filter Application...
echo.
python opencv_camera_filter.py

pause
