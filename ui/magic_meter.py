"""
Magic meter for tracking invisibility energy
"""
import cv2
import numpy as np
from typing import Tuple


class MagicMeter:
    """
    Tracks and displays magic energy for invisibility
    """
    
    def __init__(self, max_energy: float = 100.0, 
                 depletion_rate_moving: float = 0.5,
                 depletion_rate_still: float = 0.0,
                 regeneration_rate: float = 0.3,
                 movement_threshold: float = 5.0):
        """
        Initialize magic meter
        
        Args:
            max_energy: Maximum energy capacity
            depletion_rate_moving: Energy lost per frame when moving
            depletion_rate_still: Energy lost per frame when still
            regeneration_rate: Energy gained per frame when not using cloak
            movement_threshold: Movement threshold to detect motion
        """
        self.max_energy = max_energy
        self.current_energy = max_energy
        self.depletion_rate_moving = depletion_rate_moving
        self.depletion_rate_still = depletion_rate_still
        self.regeneration_rate = regeneration_rate
        self.movement_threshold = movement_threshold
        
        self.prev_frame = None
        self.is_moving = False
    
    def update(self, frame: np.ndarray, is_cloak_active: bool):
        """
        Update magic energy based on activity
        
        Args:
            frame: Current frame for movement detection
            is_cloak_active: Whether invisibility cloak is active
        """
        # Detect movement
        self.is_moving = self._detect_movement(frame)
        
        if is_cloak_active:
            # Deplete energy when cloak is active
            if self.is_moving:
                self.current_energy -= self.depletion_rate_moving
            else:
                self.current_energy -= self.depletion_rate_still
        else:
            # Regenerate energy when cloak is inactive
            self.current_energy += self.regeneration_rate
        
        # Clamp energy
        self.current_energy = max(0, min(self.current_energy, self.max_energy))
        
        # Store frame for next update
        self.prev_frame = frame.copy()
    
    def _detect_movement(self, frame: np.ndarray) -> bool:
        """
        Detect if there is significant movement in frame
        
        Args:
            frame: Current frame
        
        Returns:
            True if movement detected
        """
        if self.prev_frame is None:
            return False
        
        # Convert to grayscale
        gray_curr = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray_prev = cv2.cvtColor(self.prev_frame, cv2.COLOR_BGR2GRAY)
        
        # Calculate frame difference
        diff = cv2.absdiff(gray_curr, gray_prev)
        
        # Threshold
        _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
        
        # Calculate movement score
        movement_score = np.sum(thresh) / (frame.shape[0] * frame.shape[1])
        
        return movement_score > self.movement_threshold
    
    def get_energy_level(self) -> float:
        """
        Get current energy level (0-1)
        
        Returns:
            Energy level as percentage
        """
        return self.current_energy / self.max_energy
    
    def get_energy_state(self) -> str:
        """
        Get current energy state
        
        Returns:
            'full', 'high', 'medium', 'low', or 'depleted'
        """
        level = self.get_energy_level()
        
        if level >= 0.9:
            return 'full'
        elif level >= 0.6:
            return 'high'
        elif level >= 0.3:
            return 'medium'
        elif level > 0:
            return 'low'
        else:
            return 'depleted'
    
    def can_use_cloak(self) -> bool:
        """
        Check if there is enough energy to use cloak
        
        Returns:
            True if energy available
        """
        return self.current_energy > 0
    
    def reset(self):
        """Reset energy to maximum"""
        self.current_energy = self.max_energy
    
    def draw(self, frame: np.ndarray, position: Tuple[int, int] = (50, 600)):
        """
        Draw magic meter on frame
        
        Args:
            frame: Frame to draw on
            position: Position (x, y) to draw meter
        """
        x, y = position
        meter_width = 300
        meter_height = 30
        
        # Background
        cv2.rectangle(frame, (x, y), (x + meter_width, y + meter_height),
                     (50, 50, 50), -1)
        cv2.rectangle(frame, (x, y), (x + meter_width, y + meter_height),
                     (200, 200, 200), 2)
        
        # Energy bar
        energy_width = int((self.current_energy / self.max_energy) * meter_width)
        
        # Color based on energy level
        state = self.get_energy_state()
        if state in ['full', 'high']:
            color = (0, 255, 0)  # Green
        elif state == 'medium':
            color = (0, 255, 255)  # Yellow
        elif state == 'low':
            color = (0, 165, 255)  # Orange
        else:
            color = (0, 0, 255)  # Red
        
        cv2.rectangle(frame, (x, y), (x + energy_width, y + meter_height),
                     color, -1)
        
        # Text
        text = f"Magic Energy: {int(self.current_energy)}/{int(self.max_energy)}"
        cv2.putText(frame, text, (x, y - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 215, 0), 2)
        
        # Movement indicator
        if self.is_moving:
            cv2.putText(frame, "MOVING", (x + meter_width + 20, y + 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
        else:
            cv2.putText(frame, "STILL", (x + meter_width + 20, y + 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)


class CloakQuality:
    """
    Manages invisibility cloak quality based on energy
    """
    
    def __init__(self, magic_meter: MagicMeter):
        """
        Initialize cloak quality manager
        
        Args:
            magic_meter: Magic meter instance
        """
        self.magic_meter = magic_meter
    
    def get_alpha(self) -> float:
        """
        Get cloak alpha based on energy level
        Low energy = more visible
        
        Returns:
            Alpha value (0-1) for invisibility
        """
        energy_level = self.magic_meter.get_energy_level()
        
        if energy_level >= 0.6:
            return 1.0  # Full invisibility
        elif energy_level >= 0.3:
            return 0.7 + (energy_level - 0.3) / 0.3 * 0.3  # 0.7 to 1.0
        elif energy_level > 0:
            return 0.3 + (energy_level / 0.3) * 0.4  # 0.3 to 0.7
        else:
            return 0.0  # No invisibility
    
    def get_flicker_intensity(self) -> float:
        """
        Get flicker intensity based on energy
        Low energy = more flickering
        
        Returns:
            Flicker intensity (0-1)
        """
        energy_level = self.magic_meter.get_energy_level()
        
        if energy_level >= 0.6:
            return 0.0  # No flicker
        elif energy_level >= 0.3:
            return (0.6 - energy_level) / 0.3 * 0.3  # 0 to 0.3
        else:
            return 0.3 + (0.3 - energy_level) / 0.3 * 0.5  # 0.3 to 0.8
    
    def should_flicker(self, frame_count: int) -> bool:
        """
        Determine if cloak should flicker this frame
        
        Args:
            frame_count: Current frame number
        
        Returns:
            True if should flicker
        """
        flicker_intensity = self.get_flicker_intensity()
        
        if flicker_intensity == 0:
            return False
        
        # Flicker more frequently with lower energy
        flicker_frequency = int(30 * (1 - flicker_intensity))
        
        if flicker_frequency == 0:
            return True
        
        return frame_count % flicker_frequency == 0
