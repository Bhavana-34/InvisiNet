# 🔧 INSTALLATION & SETUP GUIDE

## 📋 Prerequisites

- **Python 3.8+** (Recommended: Python 3.9 or 3.10)
- **Webcam** (Built-in or external)
- **Windows/Linux/Mac** (Tested on Windows 11)
- **4GB+ RAM** (8GB recommended)
- **GPU** (Optional, for faster processing)

---

## 🚀 Quick Start (5 Minutes)

### 1. Clone/Download the Repository

```bash
# If you have git
git clone <your-repo-url>
cd Invisible-Cloak

# Or download and extract the ZIP file
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** This may take 5-10 minutes as it downloads PyTorch and other libraries.

### 4. Run the Application

```bash
python main.py
```

---

## 🎮 First Time Setup

When you run the application:

1. **Background Capture** (Automatic)
   - The app will display a countdown
   - **IMPORTANT:** Step out of the camera frame!
   - Stay out until you see "Background captured successfully!"
   - This takes ~5 seconds

2. **Ready to Use!**
   - Once background is captured, you're ready
   - Press 'H' to see all controls
   - Start with 'D' to activate invisibility

---

## 📦 Detailed Installation

### Option 1: Pip Install (Recommended)

```bash
# Install all dependencies
pip install -r requirements.txt

# Verify installation
python -c "import cv2; import mediapipe; print('All packages installed!')"
```

### Option 2: Manual Installation

If you encounter issues, install packages individually:

```bash
# Core libraries
pip install opencv-python==4.8.1.78
pip install numpy==1.24.3

# MediaPipe for segmentation
pip install mediapipe==0.10.9

# PyTorch (CPU version)
pip install torch==2.1.0 torchvision==0.16.0 --index-url https://download.pytorch.org/whl/cpu

# Additional libraries
pip install pillow scipy
pip install segmentation-models-pytorch
pip install albumentations
```

### Option 3: GPU Support (CUDA)

For NVIDIA GPU users:

```bash
# Install PyTorch with CUDA support
pip install torch==2.1.0 torchvision==0.16.0 --index-url https://download.pytorch.org/whl/cu118

# Then install other packages
pip install -r requirements.txt
```

---

## 🔧 Troubleshooting

### Issue: Camera Not Found

**Error:** `Could not open camera!`

**Solutions:**
1. Check camera permissions in Windows Settings
2. Close other apps using camera (Skype, Teams, etc.)
3. Try different camera index:
   ```python
   # In main.py, line 25, change:
   self.cap = cv2.VideoCapture(0)  # Try 1, 2, etc.
   ```

### Issue: MediaPipe Import Error

**Error:** `No module named 'mediapipe'`

**Solutions:**
```bash
# Reinstall mediapipe
pip uninstall mediapipe
pip install mediapipe==0.10.9

# If still fails, try:
pip install --upgrade pip
pip install mediapipe
```

### Issue: Slow Performance

**Symptoms:** Low FPS, laggy video

**Solutions:**
1. **Lower resolution** (in utils/config.py):
   ```python
   CAMERA_WIDTH = 640  # Reduce from 1280
   CAMERA_HEIGHT = 480  # Reduce from 720
   ```

2. **Disable heavy effects** (in utils/config.py):
   ```python
   MAGIC_EFFECTS = {
       'sparkle': {'enabled': False},  # Disable particles
       'trail': {'enabled': False}
   }
   ```

3. **Use GPU** (if available):
   - Install CUDA PyTorch (see Option 3 above)

### Issue: PyTorch Installation Fails

**Error:** `Could not find a version that satisfies torch`

**Solution:**
```bash
# Install without version constraints
pip install torch torchvision

# Or use CPU-only version
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### Issue: Background Not Capturing Correctly

**Symptoms:** You're partially visible even when invisible

**Solutions:**
1. **Recapture background**:
   - Restart the application
   - Ensure you're completely out of frame
   - Use a static background (no moving objects)

2. **Better lighting**:
   - Avoid shadows on background
   - Use consistent lighting

3. **Adjust threshold** (in core/segmentation.py):
   ```python
   self.confidence_threshold = 0.5  # Lower for less aggressive segmentation
   ```

---

## ⚙️ Configuration

### Camera Settings

Edit `utils/config.py`:

```python
# Camera resolution
CAMERA_WIDTH = 1280  # Reduce for better performance
CAMERA_HEIGHT = 720

# Camera FPS
CAMERA_FPS = 30  # Reduce to 15-20 if laggy
```

### Effect Intensity

Adjust effects in `utils/config.py`:

```python
# Reduce particle count for performance
MAGIC_EFFECTS = {
    'sparkle': {
        'enabled': True,
        'particle_count': 50,  # Reduce from 100
    }
}

# Adjust magic meter sensitivity
MAGIC_METER = {
    'depletion_rate_moving': 0.3,  # Slower depletion
    'regeneration_rate': 0.5,  # Faster regeneration
}
```

---

## 🧪 Testing Your Installation

### Test 1: Camera Access

```python
# test_camera.py
import cv2

cap = cv2.VideoCapture(0)
ret, frame = cap.read()

if ret:
    print("✅ Camera working!")
    cv2.imshow("Test", frame)
    cv2.waitKey(2000)
else:
    print("❌ Camera not accessible")

cap.release()
cv2.destroyAllWindows()
```

### Test 2: MediaPipe Segmentation

```python
# test_segmentation.py
import cv2
import mediapipe as mp

mp_selfie = mp.solutions.selfie_segmentation
segmentation = mp_selfie.SelfieSegmentation()

cap = cv2.VideoCapture(0)
ret, frame = cap.read()

if ret:
    results = segmentation.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    print("✅ Segmentation working!")
else:
    print("❌ Segmentation failed")

cap.release()
segmentation.close()
```

### Test 3: Full System

```bash
# Run with verbose output
python main.py

# Expected output:
# 🪄 Initializing Invisible Cloak...
# ✅ Camera initialized
# ✅ Segmentation model loaded successfully!
# ✅ All systems initialized!
```

---

## 📊 Performance Optimization

### For Low-End Systems

1. **Reduce resolution**: 640x480
2. **Disable particles**: Set `sparkle['enabled'] = False`
3. **Reduce smoothing**: Lower `TEMPORAL_SMOOTHING` to 0.5
4. **Simplify effects**: Use only 'ripple' transition

### For High-End Systems

1. **Increase resolution**: 1920x1080
2. **Enable all effects**: Full particle counts
3. **Add post-processing**: Motion blur, bloom
4. **Multiple cameras**: Support dual-camera setup

---

## 🔒 Security & Privacy

- **No data collection**: Everything runs locally
- **No internet required**: After installation
- **Camera privacy**: Close app when not in use
- **Code is open**: Review all source code

---

## 📚 Additional Resources

- **OpenCV Docs**: https://docs.opencv.org/
- **MediaPipe Guide**: https://google.github.io/mediapipe/
- **PyTorch Tutorials**: https://pytorch.org/tutorials/

---

## 🆘 Still Having Issues?

1. **Check Python version**: `python --version` (Should be 3.8+)
2. **Update pip**: `pip install --upgrade pip`
3. **Clear pip cache**: `pip cache purge`
4. **Reinstall all**: 
   ```bash
   pip uninstall -r requirements.txt -y
   pip install -r requirements.txt
   ```

---

## ✅ System Requirements Summary

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Python | 3.8 | 3.10 |
| RAM | 4GB | 8GB+ |
| CPU | Dual-core 2.0GHz | Quad-core 2.5GHz+ |
| GPU | Integrated | NVIDIA (CUDA) |
| Webcam | 720p | 1080p |
| OS | Win10/Ubuntu 20.04 | Win11/Ubuntu 22.04 |

---

Happy invisibility! 🪄✨
