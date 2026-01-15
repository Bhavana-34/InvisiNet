"""
Background capture module
Captures and stores the background for invisibility effect
"""
import cv2
import numpy as np
from typing import Optional
import time


class BackgroundCapture:
    """Handles background capture and management"""
    
    def __init__(self, num_frames: int = 60):
        """
        Initialize background capture
        
        Args:
            num_frames: Number of frames to capture for averaging
        """
        self.num_frames = num_frames
        self.background: Optional[np.ndarray] = None
        self.is_captured = False
    
    def capture(self, cap: cv2.VideoCapture, countdown: int = 3) -> np.ndarray:
        """
        Capture background with countdown
        
        Args:
            cap: Video capture object
            countdown: Countdown duration in seconds
        
        Returns:
            Captured background image
        """
        print("🪄 Preparing to capture background...")
        print("⚡ Please step out of the frame!")
        
        # Countdown
        for i in range(countdown, 0, -1):
            ret, frame = cap.read()
            if ret:
                display_frame = frame.copy()
                
                # Draw countdown
                text = f"Capturing in {i}..."
                cv2.putText(display_frame, text, (50, 100),
                           cv2.FONT_HERSHEY_DUPLEX, 2, (0, 255, 255), 3)
                
                cv2.imshow("Invisible Cloak", display_frame)
                cv2.waitKey(1000)
        
        print("📸 Capturing background frames...")
        
        # Capture multiple frames for averaging
        frames = []
        for i in range(self.num_frames):
            ret, frame = cap.read()
            if ret:
                frames.append(frame)
                
                # Show progress
                display_frame = frame.copy()
                progress = (i + 1) / self.num_frames
                cv2.rectangle(display_frame, (50, 150), 
                            (50 + int(700 * progress), 180), (0, 255, 0), -1)
                cv2.putText(display_frame, f"Capturing: {int(progress * 100)}%",
                           (50, 140), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
                
                cv2.imshow("Invisible Cloak", display_frame)
                cv2.waitKey(1)
        
        # Average frames to reduce noise
        self.background = np.median(frames, axis=0).astype(np.uint8)
        self.is_captured = True
        
        print("✅ Background captured successfully!")
        time.sleep(1)
        
        return self.background
    
    def get_background(self) -> Optional[np.ndarray]:
        """
        Get the captured background
        
        Returns:
            Background image or None if not captured
        """
        return self.background
    
    def update_background(self, new_background: np.ndarray):
        """
        Update the background image
        
        Args:
            new_background: New background image
        """
        self.background = new_background
        self.is_captured = True
    
    def reset(self):
        """Reset the background capture"""
        self.background = None
        self.is_captured = False
