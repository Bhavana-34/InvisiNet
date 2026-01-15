# 🪄 Invisible Cloak - AI Magic System

**"Inspired by the Harry Potter invisibility cloak, this project recreates a magical illusion using AI, where invisibility is not just ON/OFF, but a living, interactive spell."**

> ⚡ **[Quick Start Guide](QUICK_START.md)** | 📖 **[Installation](INSTALL.md)** | 📚 **[Usage Guide](USAGE.md)** | 🎬 **[Demo Tips](DEMO_GUIDE.md)**

## ✨ Features

### 🪄 Spell-Based Controls
- **"Disillusionment"** - Activate invisibility
- **"Finite"** - Remove invisibility
- **"Revelio"** - Partial reveal
- **Wand wave** - Gesture-based control

### 🎬 Cinematic Effects
- Ripple wave transformation
- Sparkle dissolve animation
- Smoke + shimmer fade
- Pixel magic dust trail

### 🎯 Advanced Invisibility
- **Partial Invisibility** - Torso invisible, hands/face visible
- **Marauder's Map Mode** - Outline and glow effects
- **Magic Meter** - Energy bar that depletes with movement
- **Environment Interaction** - Reacts to lighting and motion

## 🧠 Technology Stack
- **Deep Learning**: U-Net segmentation for person detection
- **Computer Vision**: OpenCV for real-time processing
- **Pose Estimation**: MediaPipe for body tracking
- **Gesture Recognition**: Hand tracking for spell casting
- **AR Effects**: Custom shader-like effects engine

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the magical application
python main.py
```

## 🎮 Controls

### Keyboard
- `D` - Cast "Disillusionment" (activate cloak)
- `F` - Cast "Finite" (deactivate cloak)
- `R` - Cast "Revelio" (partial reveal)
- `M` - Toggle "Marauder's Map" mode
- `Q` - Quit

### Gestures
- ✋ Open palm → Activate cloak
- ✊ Closed fist → Deactivate cloak
- ☝️ Index finger point → Partial reveal

## 📁 Project Structure

```
Invisible-Cloak/
├── main.py                    # 🎬 Main application entry point
├── run.bat / run.sh           # 🚀 Quick start scripts
│
├── 📂 core/                   # Core invisibility system
│   ├── __init__.py
│   ├── cloak_engine.py       # Main invisibility rendering engine
│   ├── segmentation.py       # Deep learning person segmentation
│   └── background.py         # Background capture & management
│
├── 📂 effects/                # Visual effects & transitions
│   ├── __init__.py
│   ├── transitions.py        # Ripple, dissolve, smoke effects
│   ├── particles.py          # Sparkle particles & magic trail
│   └── shaders.py            # Edge glow, aura, distortion
│
├── 📂 controls/               # Input handling
│   ├── __init__.py
│   ├── gesture.py            # Hand gesture recognition
│   └── spells.py             # Spell system & bindings
│
├── 📂 ui/                     # User interface
│   ├── __init__.py
│   ├── interface.py          # Hogwarts-themed UI
│   └── magic_meter.py        # Energy meter & cloak quality
│
├── 📂 utils/                  # Utilities & config
│   ├── __init__.py
│   ├── config.py             # All configuration settings
│   └── helpers.py            # Helper functions
│
├── 📄 requirements.txt        # Python dependencies
├── 📄 .gitignore             # Git ignore rules
│
└── 📚 Documentation/
    ├── README.md             # This file
    ├── INSTALL.md            # Installation guide
    ├── USAGE.md              # Usage instructions
    └── DEMO_GUIDE.md         # Demo recording guide
```

## 🎥 Demo Flow

1. **Normal camera view**
2. **Cast spell** 🪄 (gesture or keyboard)
3. **Cloak ripples** → gradual vanishing
4. **Move** → magic trail follows
5. **Partial reveal** → hands/face visible
6. **Spell ends** → cinematic reappearance

## 📊 Magic Meter System

- **Full Energy**: Perfect invisibility
- **Medium**: Flickering edges
- **Low**: Partial visibility
- **Depletes**: With movement
- **Regenerates**: When standing still

## 🌟 Unique Features

This project goes beyond typical "green screen replacement":
- ✅ Real-time deep learning segmentation
- ✅ Pose-aware partial invisibility
- ✅ Cinematic transformation effects
- ✅ Interactive spell casting
- ✅ Gamification mechanics
- ✅ Harry Potter lore integration

## 🎓 Educational Value

Demonstrates:
- **Computer Vision**: Real-time image processing, segmentation, edge detection
- **Deep Learning**: MediaPipe segmentation, pose estimation, inference optimization
- **Real-Time Processing**: Video frame processing at 30 FPS
- **AR Effects**: Particle systems, transitions, visual shaders
- **Software Architecture**: Modular design, separation of concerns
- **UI/UX Design**: Thematic interface, gamification mechanics
- **Creative Problem-Solving**: Combining multiple technologies creatively

## 📸 Screenshots & Demo

### Main Interface
The Hogwarts-themed UI with golden accents and magical aesthetic:
- Title bar with decorative elements
- Real-time FPS counter
- Magic energy meter with color-coded states
- Interactive help panel with spell bindings

### Spell Effects
1. **Disillusionment**: Full invisibility with ripple transition
2. **Revelio**: Partial invisibility showing hands/face
3. **Marauder's Map**: Golden outline with glow effect
4. **Finite**: Smooth reappearance with dissolve effect

### Magic Meter System
- Green: Full energy, perfect invisibility
- Yellow: Medium energy, slight flicker
- Orange: Low energy, visible flickering
- Red: Depleted, cloak failing

## 🏆 What Makes This Special

This isn't just another "invisible cloak" project. Here's what sets it apart:

### 1. **Real AI, Not Green Screen**
- Uses MediaPipe's selfie segmentation model
- Real-time person detection and masking
- Works with ANY background (no green screen needed)
- Handles complex poses and movements

### 2. **Cinematic Quality Effects**
- Multiple transition types (ripple, dissolve, shimmer, smoke)
- Particle systems with 500+ simultaneous particles
- Temporal smoothing for professional look
- Custom shader-like effects

### 3. **Interactive Spell System**
- Gesture recognition using MediaPipe Hands
- Spell cooldown mechanics
- Visual feedback for casting
- Multiple spell types with unique effects

### 4. **Gamification**
- Magic energy meter that depletes with movement
- Standing still regenerates energy
- Low energy causes cloak flickering
- Strategy element: when to use cloak

### 5. **Professional Architecture**
- Modular, maintainable codebase
- Configurable settings
- Clean separation of concerns
- Extensible for new features

### 6. **Harry Potter Lore Integration**
- Authentic spell names and effects
- Marauder's Map mode
- Thematic UI design
- Easter eggs and references

## 🎯 Use Cases

### 📚 Educational
- Computer vision course projects
- Deep learning deployment demo
- Real-time processing tutorial
- AR/VR fundamentals

### 💼 Portfolio
- Demonstrates technical skills
- Shows creativity and problem-solving
- Full-stack project (CV + DL + UI)
- Great conversation starter in interviews

### 🎬 Content Creation
- YouTube tech demos
- TikTok/Instagram Reels
- LinkedIn professional content
- Twitter tech threads

### 🎮 Entertainment
- Party trick / magic show
- Photo booth at events
- Interactive art installation
- Gaming/streaming overlay

## 🛠️ Technical Highlights

### Performance
- **30 FPS** on mid-range hardware
- **<100ms latency** for segmentation
- **Real-time** particle rendering
- **Optimized** for CPU and GPU

### Algorithms
- MediaPipe Selfie Segmentation
- MediaPipe Pose Estimation
- MediaPipe Hand Tracking
- Temporal smoothing with exponential moving average
- Morphological operations for mask refinement
- Optical flow for motion detection

### Technologies
- **Python 3.8+**: Modern Python features
- **OpenCV**: Computer vision operations
- **MediaPipe**: ML model inference
- **NumPy**: Numerical computations
- **PyTorch**: Deep learning framework

---

*"The magic is visual — the brain is deep learning."* ✨

## 🚀 Quick Start

```bash
# Clone repository
git clone <your-repo-url>
cd Invisible-Cloak

# Run setup script (automatically installs everything)
./run.sh        # Linux/Mac
run.bat         # Windows

# Or manual installation
pip install -r requirements.txt
python main.py
```

**Note:** First run will capture background - step out of frame when prompted!

---

## 📞 Support & Contribution

- **Issues**: Found a bug? Open an issue!
- **Features**: Have an idea? Submit a feature request!
- **PRs**: Improvements welcome!
- **Star ⭐**: If you find this useful!

## 📄 License

This project is open source and available under the MIT License.

---

**Created with ✨ magic and 💻 code**
