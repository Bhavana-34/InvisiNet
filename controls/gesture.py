"""
Gesture recognition for spell casting
"""
import cv2
import numpy as np
import mediapipe as mp
from typing import Optional, Tuple
from enum import Enum


class Gesture(Enum):
    """Recognized gestures"""
    NONE = "none"
    OPEN_PALM = "open_palm"
    CLOSED_FIST = "closed_fist"
    INDEX_POINT = "index_point"
    PEACE_SIGN = "peace_sign"
    THUMBS_UP = "thumbs_up"


class GestureRecognizer:
    """
    Recognizes hand gestures for spell casting
    """
    
    def __init__(self):
        """Initialize gesture recognizer"""
        # MediaPipe gesture recognition disabled due to API incompatibility
        self.mp_hands = None
        self.hands = None
        self.mp_drawing = None
        self.last_gesture = Gesture.NONE
        self.gesture_confidence = 0.0
        
        # Gesture hold time for confirmation
        self.gesture_hold_time = 0.0
        self.gesture_threshold = 0.5  # seconds
    
    def recognize(self, frame: np.ndarray, dt: float = 0.033) -> Tuple[Gesture, float, bool]:
        """
        Recognize gesture in frame
        
        Args:
            frame: Input frame (BGR)
            dt: Delta time for gesture hold tracking
        
        Returns:
            Tuple of (gesture, confidence, is_confirmed)
        """
        # Gesture recognition disabled
        return Gesture.NONE, 0.0, False
    
    def _classify_gesture(self, landmarks) -> Tuple[Gesture, float]:
        """
        Classify hand gesture from landmarks
        
        Args:
            landmarks: MediaPipe hand landmarks
        
        Returns:
            Tuple of (gesture, confidence)
        """
        # Extract landmark positions
        tips = [landmarks.landmark[i] for i in [4, 8, 12, 16, 20]]  # Finger tips
        mcp = [landmarks.landmark[i] for i in [2, 5, 9, 13, 17]]  # MCP joints
        
        # Check which fingers are extended
        fingers_up = []
        
        # Thumb (special case)
        if tips[0].x < mcp[0].x:  # Assuming right hand
            fingers_up.append(True)
        else:
            fingers_up.append(False)
        
        # Other fingers
        for i in range(1, 5):
            if tips[i].y < mcp[i].y:
                fingers_up.append(True)
            else:
                fingers_up.append(False)
        
        # Classify gesture based on fingers
        fingers_count = sum(fingers_up)
        
        # Open palm - all fingers up
        if fingers_count == 5:
            return Gesture.OPEN_PALM, 0.95
        
        # Closed fist - no fingers up
        elif fingers_count == 0:
            return Gesture.CLOSED_FIST, 0.95
        
        # Index pointing - only index finger up
        elif fingers_count == 1 and fingers_up[1]:
            return Gesture.INDEX_POINT, 0.9
        
        # Peace sign - index and middle fingers up
        elif fingers_count == 2 and fingers_up[1] and fingers_up[2]:
            return Gesture.PEACE_SIGN, 0.9
        
        # Thumbs up - only thumb up
        elif fingers_count == 1 and fingers_up[0]:
            return Gesture.THUMBS_UP, 0.85
        
        return Gesture.NONE, 0.0
    
    def draw_landmarks(self, frame: np.ndarray, draw_gesture: bool = True) -> np.ndarray:
        """
        Draw hand landmarks and gesture on frame
        
        Args:
            frame: Input frame
            draw_gesture: Whether to draw gesture text
        
        Returns:
            Frame with landmarks drawn
        """
        # Gesture recognition disabled
        annotated_frame = frame.copy()
        cv2.putText(annotated_frame, "Gesture recognition disabled", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (128, 128, 128), 2)
        return annotated_frame
    
    def __del__(self):
        """Cleanup"""
        pass  # No cleanup needed


class WandTracker:
    """
    Track wand-like object (like a stick or finger for wand waving)
    """
    
    def __init__(self):
        """Initialize wand tracker"""
        self.trail_points = []
        self.max_trail_length = 30
        self.wand_tip = None
    
    def track(self, frame: np.ndarray) -> Optional[Tuple[int, int]]:
        """
        Track wand tip position
        
        Args:
            frame: Input frame
        
        Returns:
            Wand tip position (x, y) or None
        """
        # Disabled - MediaPipe gesture recognition not available
        return None
    
    def draw_trail(self, frame: np.ndarray, color: Tuple[int, int, int] = (255, 215, 0)):
        """
        Draw wand trail
        
        Args:
            frame: Input frame
            color: Trail color (BGR)
        
        Returns:
            Frame with trail drawn
        """
        if len(self.trail_points) < 2:
            return frame
        
        result = frame.copy()
        
        # Draw trail with fading effect
        for i in range(1, len(self.trail_points)):
            alpha = i / len(self.trail_points)
            thickness = int(alpha * 5) + 1
            
            pt1 = self.trail_points[i-1]
            pt2 = self.trail_points[i]
            
            cv2.line(result, pt1, pt2, color, thickness)
        
        # Draw sparkles at tip
        if self.wand_tip:
            cv2.circle(result, self.wand_tip, 8, (255, 255, 255), -1)
            cv2.circle(result, self.wand_tip, 12, color, 2)
        
        return result
    
    def detect_wave_pattern(self) -> bool:
        """
        Detect if trail forms a wave pattern (spell casting motion)
        
        Returns:
            True if wave pattern detected
        """
        if len(self.trail_points) < 20:
            return False
        
        # Simple pattern detection: check for zigzag motion
        direction_changes = 0
        prev_dir = None
        
        for i in range(1, len(self.trail_points)):
            x_diff = self.trail_points[i][0] - self.trail_points[i-1][0]
            
            if abs(x_diff) > 5:  # Minimum movement threshold
                curr_dir = 'right' if x_diff > 0 else 'left'
                
                if prev_dir and prev_dir != curr_dir:
                    direction_changes += 1
                
                prev_dir = curr_dir
        
        # Wave detected if multiple direction changes
        return direction_changes >= 3
    
    def clear_trail(self):
        """Clear the wand trail"""
        self.trail_points.clear()
        self.wand_tip = None
