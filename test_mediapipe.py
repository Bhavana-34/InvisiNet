"""
Simple test to verify MediaPipe is working correctly
"""
import cv2
import numpy as np

try:
    from mediapipe.python.solutions import selfie_segmentation
    print("✅ MediaPipe import successful (new API)")
    
    # Test initialization
    seg = selfie_segmentation.SelfieSegmentation(model_selection=1)
    print("✅ Selfie segmentation initialized")
    
    # Try with a dummy frame
    dummy_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    rgb_frame = cv2.cvtColor(dummy_frame, cv2.COLOR_BGR2RGB)
    results = seg.process(rgb_frame)
    print("✅ Segmentation processing works")
    
    seg.close()
    print("\n🎉 All MediaPipe tests passed!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
