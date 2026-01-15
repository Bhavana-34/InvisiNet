# 🎓 USAGE GUIDE - Invisible Cloak

## 🎮 Controls Reference

### Keyboard Controls

| Key | Spell/Action | Effect |
|-----|--------------|--------|
| `D` | Disillusionment | Activate full invisibility |
| `F` | Finite Incantatem | Deactivate invisibility |
| `R` | Revelio | Partial invisibility (reveal mode) |
| `M` | Marauder's Map | Toggle outline/glow mode |
| `H` | Help | Show/hide controls panel |
| `G` | Gesture Debug | Show/hide hand landmarks |
| `Q` | Quit | Exit application |

### Gesture Controls (Optional)

| Gesture | Spell | How to Perform |
|---------|-------|----------------|
| ✋ Open Palm | Disillusionment | Show open hand to camera |
| ✊ Closed Fist | Finite | Make a fist |
| ☝️ Index Point | Revelio | Point with index finger |
| ✌️ Peace Sign | Lumos | Two fingers (V sign) |

**Note:** Hold gesture for 0.5 seconds to confirm spell cast.

---

## 🪄 Spell System Guide

### 1. Disillusionment Charm 🔮

**What it does:** Makes you completely invisible

**How to use:**
1. Press `D` or show open palm ✋
2. Watch the ripple effect spread
3. Sparkles appear as you vanish
4. Move around - magic trail follows you

**Tips:**
- Stand still to conserve magic energy
- Moving too much depletes energy faster
- Works best with plain background

**Magic Energy:** High consumption when moving

---

### 2. Finite Incantatem ⚡

**What it does:** Ends all magical effects

**How to use:**
1. Press `F` or make a fist ✊
2. Dissolve effect plays
3. You gradually reappear
4. Energy regeneration begins

**Tips:**
- Use this when magic energy is low
- Good for dramatic reveals
- Fastest way to end invisibility

**Magic Energy:** No consumption, starts regeneration

---

### 3. Revelio 👁️

**What it does:** Partial invisibility with selective reveal

**How to use:**
1. Press `R` or point with index finger ☝️
2. Shimmer effect activates
3. Torso becomes mostly invisible
4. Hands and face remain visible

**Tips:**
- Perfect for "partially hidden" effect
- Shows off body part segmentation
- Uses pose estimation for precision
- Great for demonstrations

**Magic Energy:** Medium consumption

---

### 4. Marauder's Map Mode 🗺️

**What it does:** Shows outline/silhouette with golden glow

**How to use:**
1. Press `M` to toggle on/off
2. Golden outline appears around you
3. Glow effect creates "map" feel
4. Background becomes visible

**Tips:**
- Inspired by "I solemnly swear..."
- Creates footprint trail (visual effect)
- Best for tracking movements
- No body disappearance, just outline

**Magic Energy:** Low consumption

---

## 📊 Magic Meter System

### Understanding the Meter

The magic energy bar shows your invisibility power:

- **🟢 Green (60-100%)**: Full invisibility, stable cloak
- **🟡 Yellow (30-60%)**: Good invisibility, slight flicker
- **🟠 Orange (10-30%)**: Weak invisibility, visible flickering
- **🔴 Red (0-10%)**: Barely invisible, heavy flicker

### Energy Mechanics

**Depletion:**
- Standing still: Very slow depletion
- Walking/moving: Fast depletion
- Running/quick movements: Very fast depletion

**Regeneration:**
- Cloak deactivated: Moderate regeneration
- Standing still with cloak: Slow regeneration
- Moving with cloak: No regeneration

**Strategy:**
- Activate cloak when needed
- Stand still in critical moments
- Deactivate to recharge quickly

---

## 🎬 Effect Descriptions

### Transition Effects

#### Ripple Wave
- Spreads from center outward
- Multiple wave fronts
- Used when activating Disillusionment
- Duration: ~1.5 seconds

#### Dissolve
- Pixelated disappearance
- Block-based random fade
- Used when deactivating spells
- Duration: ~2 seconds

#### Shimmer
- Glittery fade effect
- Random sparkle pattern
- Used for Revelio activation
- Duration: ~1.5 seconds

### Particle Effects

#### Sparkles
- 100-500 particles
- Gold/white colored
- Emitted from body edges
- Lifetime: 1-2 seconds

#### Magic Trail
- Follows movement
- Golden glow trail
- Fades gradually
- Max 15 frames long

---

## 🎯 Use Cases & Scenarios

### 1. Perfect for Demos/Presentations

**Setup:**
1. Position camera to show full body
2. Ensure good lighting
3. Plain background recommended
4. Start with help panel visible (`H`)

**Demo Flow:**
```
Normal view → Press D → Ripple effect → Invisible!
Move around → Show trail → Stand still → Energy regenerates
Press R → Partial reveal → Wave at camera
Press M → Marauder's Map → Show outline
Press F → Reappear → Demo complete!
```

### 2. Social Media Content

**TikTok/Reels:**
- Quick spell changes (fast cuts)
- Dramatic poses during transitions
- Show magic meter depletion
- End with Marauder's Map reveal

**YouTube:**
- Explain each effect as you demo
- Show technical aspects (segmentation mask)
- Multiple angle shots
- Add background music

### 3. Educational/Portfolio

**What to showcase:**
- Real-time segmentation (not green screen)
- Multiple rendering modes
- Gesture recognition accuracy
- Gamification mechanics
- Technical stack integration

### 4. Fun with Friends

**Party tricks:**
- "Magic show" with spell casting
- Hide and seek with invisibility
- Photo ops with partial visibility
- Race against magic meter

---

## 🔧 Customization Guide

### Changing Transition Effects

Edit `utils/config.py`:

```python
MAGIC_EFFECTS = {
    'ripple': {
        'enabled': True,      # Toggle on/off
        'duration': 1.5,      # Seconds
        'intensity': 0.8      # 0-1 scale
    }
}
```

### Adjusting Magic Meter

```python
MAGIC_METER = {
    'max_energy': 100,              # Total capacity
    'depletion_rate_moving': 0.5,   # Energy/frame
    'regeneration_rate': 0.3,       # Energy/frame
    'movement_threshold': 5.0       # Pixels
}
```

### Modifying Colors

```python
UI = {
    'colors': {
        'primary': (139, 69, 19),    # BGR - Brown
        'secondary': (255, 215, 0),   # BGR - Gold
        'magic': (138, 43, 226)       # BGR - Purple
    }
}
```

---

## 💡 Pro Tips

### Best Practices

1. **Lighting:**
   - Avoid backlighting (silhouette)
   - Use front/side lighting
   - Consistent brightness
   - No moving shadows on background

2. **Background:**
   - Solid color preferred
   - No moving objects
   - Good contrast with clothing
   - Static during capture

3. **Clothing:**
   - Avoid green/blue (common background colors)
   - Solid colors work best
   - Contrast with background
   - Optional: Use actual cloth as "cloak"

4. **Performance:**
   - Close other camera apps
   - Reduce resolution if laggy
   - Disable heavy effects
   - Use GPU if available

### Common Mistakes to Avoid

❌ Moving during background capture
❌ Poor lighting creating harsh shadows
❌ Background matching clothing color
❌ Standing too close/far from camera
❌ Multiple people in frame (confuses segmentation)

✅ Stay completely out of frame during capture
✅ Even, diffused lighting
✅ High contrast clothing/background
✅ Center yourself, full body visible
✅ One person at a time for best results

---

## 🐛 Troubleshooting Common Issues

### Issue: "Ghost" outline visible

**Cause:** Segmentation threshold too low
**Fix:** Increase confidence threshold:
```python
# In core/segmentation.py
self.confidence_threshold = 0.8  # Increase from 0.7
```

### Issue: Flickering invisibility

**Cause:** Low magic energy or poor lighting
**Fix:** 
1. Stand still to regenerate energy
2. Improve lighting conditions
3. Increase temporal smoothing

### Issue: Hands not visible in Revelio mode

**Cause:** Pose detection not working
**Fix:**
1. Ensure full body in frame
2. Face camera directly
3. Extend arms clearly
4. Improve lighting on hands

### Issue: Gestures not recognized

**Cause:** Hand not visible or unclear gesture
**Fix:**
1. Show hand clearly to camera
2. Hold gesture for full 0.5 seconds
3. Make distinct gestures
4. Enable gesture debug (`G`) to see landmarks

---

## 📈 Performance Metrics

Expected performance on different systems:

| System | Resolution | FPS | Quality |
|--------|------------|-----|---------|
| High-end (GPU) | 1920x1080 | 30-60 | Excellent |
| Mid-range | 1280x720 | 25-30 | Good |
| Low-end | 640x480 | 15-25 | Acceptable |

**High-end:** NVIDIA RTX, 16GB RAM, i7/Ryzen 7
**Mid-range:** GTX 1060, 8GB RAM, i5/Ryzen 5  
**Low-end:** Integrated graphics, 4GB RAM, i3

---

## 🎓 Learning Opportunities

This project teaches:

1. **Computer Vision:**
   - Image segmentation
   - Background subtraction
   - Edge detection
   - Morphological operations

2. **Deep Learning:**
   - Real-time inference
   - MediaPipe integration
   - Pose estimation
   - Temporal consistency

3. **Software Engineering:**
   - Modular architecture
   - Real-time processing
   - Event handling
   - UI/UX design

4. **Creative Coding:**
   - Particle systems
   - Visual effects
   - Transition animations
   - Gamification

---

## 📚 Further Exploration

### Possible Enhancements:

1. **Voice Commands:** Add speech recognition
2. **Multi-person:** Support multiple people
3. **AR Objects:** Add virtual objects
4. **Recording:** Save video output
5. **Filters:** Instagram-style filters
6. **Backgrounds:** Custom background selection
7. **Mobile:** Port to mobile devices
8. **VR Integration:** Add VR headset support

---

## 🤝 Contributing Ideas

Want to improve the project? Consider:

- Performance optimizations
- New visual effects
- Additional spell types
- Better segmentation models
- Mobile app version
- Web browser version
- Tutorial improvements

---

Enjoy your magical powers! 🪄✨

For more help, check:
- `README.md` - Project overview
- `INSTALL.md` - Installation guide
- `DEMO_GUIDE.md` - Demo recording tips
