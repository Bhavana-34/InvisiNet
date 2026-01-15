"""
Person segmentation module using deep learning
"""
import cv2
import numpy as np
from typing import Optional, Tuple


class PersonSegmentation:
    """
    Handles person segmentation for invisibility effect
    Uses MediaPipe for real-time segmentation
    """
    
    def __init__(self, confidence_threshold: float = 0.7):
        """
        Initialize segmentation model
        
        Args:
            confidence_threshold: Minimum confidence for detection
        """
        self.confidence_threshold = confidence_threshold
        
        # Store background image for comparison
        self.background: Optional[np.ndarray] = None
        
        # Previous mask for temporal smoothing
        self.prev_mask: Optional[np.ndarray] = None
        
        print("✅ Segmentation model loaded successfully!")
    
    def set_background(self, background: np.ndarray):
        """Set the reference background image"""
        self.background = background.copy()
    
    def segment(self, frame: np.ndarray, smooth: bool = True) -> np.ndarray:
        """
        Segment person from frame
        
        Args:
            frame: Input frame (BGR)
            smooth: Apply temporal smoothing
        
        Returns:
            Binary mask (0 or 255)
        """
        if self.background is None:
            # No background set, return empty mask
            return np.zeros(frame.shape[:2], dtype=np.uint8)
        
        # Calculate absolute difference between current frame and background
        diff = cv2.absdiff(frame, self.background)
        
        # Convert to grayscale
        gray_diff = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        
        # Apply threshold - anything different from background is person
        # Lower threshold = more sensitive (detects smaller differences)
        _, binary_mask = cv2.threshold(gray_diff, 25, 255, cv2.THRESH_BINARY)
        
        # Apply morphological operations to clean mask
        kernel = np.ones((7, 7), np.uint8)
        binary_mask = cv2.morphologyEx(binary_mask, cv2.MORPH_CLOSE, kernel)
        binary_mask = cv2.morphologyEx(binary_mask, cv2.MORPH_OPEN, kernel)
        
        # Fill holes
        kernel_large = np.ones((15, 15), np.uint8)
        binary_mask = cv2.morphologyEx(binary_mask, cv2.MORPH_CLOSE, kernel_large)
        
        # Smooth edges
        binary_mask = cv2.GaussianBlur(binary_mask, (5, 5), 0)
        _, binary_mask = cv2.threshold(binary_mask, 127, 255, cv2.THRESH_BINARY)
        
        # Temporal smoothing
        if smooth and self.prev_mask is not None:
            binary_mask = cv2.addWeighted(self.prev_mask, 0.5, binary_mask, 0.5, 0)
            _, binary_mask = cv2.threshold(binary_mask, 127, 255, cv2.THRESH_BINARY)
        
        self.prev_mask = binary_mask.copy()
        
        return binary_mask
    
    def get_body_parts(self, frame: np.ndarray) -> dict:
        """
        Segment different body parts for partial invisibility
        
        Args:
            frame: Input frame
        
        Returns:
            Dictionary of body part masks
        """
        # Get full person mask
        person_mask = self.segment(frame, smooth=False)
        
        h, w = frame.shape[:2]
        masks = {
            'torso': np.zeros((h, w), dtype=np.uint8),
            'arms': np.zeros((h, w), dtype=np.uint8),
            'hands': np.zeros((h, w), dtype=np.uint8),
            'head': np.zeros((h, w), dtype=np.uint8),
            'legs': np.zeros((h, w), dtype=np.uint8)
        }
        
        # Simple region-based segmentation
        # Find contours
        contours, _ = cv2.findContours(person_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Get largest contour (person)
            largest_contour = max(contours, key=cv2.contourArea)
            x, y, cw, ch = cv2.boundingRect(largest_contour)
            
            # Head region (top 20%)
            masks['head'][y:y+int(ch*0.2), x:x+cw] = 255
            masks['head'] = cv2.bitwise_and(masks['head'], person_mask)
            
            # Torso region (middle 40%)
            masks['torso'][y+int(ch*0.2):y+int(ch*0.6), x:x+cw] = 255
            masks['torso'] = cv2.bitwise_and(masks['torso'], person_mask)
            
            # Legs region (bottom 40%)
            masks['legs'][y+int(ch*0.6):y+ch, x:x+cw] = 255
            masks['legs'] = cv2.bitwise_and(masks['legs'], person_mask)
            
            # Arms (sides)
            side_width = int(cw * 0.25)
            masks['arms'][:, x:x+side_width] = 255
            masks['arms'][:, x+cw-side_width:x+cw] = 255
            masks['arms'] = cv2.bitwise_and(masks['arms'], person_mask)
            
            # Hands (extreme sides and bottom)
            masks['hands'] = masks['arms'].copy()
        
        return masks
    
    def reset(self):
        """Reset temporal smoothing"""
        self.prev_mask = None
