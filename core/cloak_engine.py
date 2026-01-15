"""
Core invisibility cloak engine
Handles the main invisibility logic and rendering
"""
import cv2
import numpy as np
from typing import Optional, Tuple
from utils.config import INVISIBILITY_MODES, PARTIAL_INVISIBILITY, MARAUDER_MAP
from utils.helpers import apply_alpha_blend, smooth_mask, temporal_smooth


class CloakEngine:
    """
    Main engine for invisibility cloak effect
    """
    
    def __init__(self):
        """Initialize cloak engine"""
        self.mode = INVISIBILITY_MODES['OFF']
        self.is_active = False
        self.transition_progress = 0.0
        self.transition_target = 0.0
        self.transition_speed = 0.05
        
        # Previous frame for temporal consistency
        self.prev_result: Optional[np.ndarray] = None
        self.prev_mask: Optional[np.ndarray] = None
    
    def set_mode(self, mode: str):
        """
        Set invisibility mode
        
        Args:
            mode: Mode from INVISIBILITY_MODES
        """
        if mode in INVISIBILITY_MODES.values():
            self.mode = mode
            self.is_active = (mode != INVISIBILITY_MODES['OFF'])
            self.transition_target = 1.0 if self.is_active else 0.0
    
    def activate(self, mode: str = None):
        """
        Activate invisibility cloak
        
        Args:
            mode: Specific mode to activate (defaults to FULL)
        """
        if mode is None:
            mode = INVISIBILITY_MODES['FULL']
        self.set_mode(mode)
    
    def deactivate(self):
        """Deactivate invisibility cloak"""
        self.set_mode(INVISIBILITY_MODES['OFF'])
    
    def render(self, frame: np.ndarray, background: np.ndarray, 
               mask: np.ndarray, body_parts: Optional[dict] = None,
               effect_mask: Optional[np.ndarray] = None) -> np.ndarray:
        """
        Render the invisibility effect
        
        Args:
            frame: Current camera frame
            background: Background image
            mask: Person segmentation mask
            body_parts: Optional body part masks for partial invisibility
            effect_mask: Optional effect mask (for transitions)
        
        Returns:
            Rendered frame with invisibility effect
        """
        # Update transition progress
        if self.transition_progress < self.transition_target:
            self.transition_progress = min(self.transition_progress + 
                                          self.transition_speed, self.transition_target)
        elif self.transition_progress > self.transition_target:
            self.transition_progress = max(self.transition_progress - 
                                          self.transition_speed, self.transition_target)
        
        # If not active and transition complete, return original
        if not self.is_active and self.transition_progress == 0.0:
            return frame
        
        # Apply effect based on mode
        if self.mode == INVISIBILITY_MODES['FULL']:
            result = self._render_full_invisibility(frame, background, mask, 
                                                    effect_mask)
        elif self.mode == INVISIBILITY_MODES['PARTIAL']:
            result = self._render_partial_invisibility(frame, background, mask, 
                                                       body_parts, effect_mask)
        elif self.mode == INVISIBILITY_MODES['MARAUDER']:
            result = self._render_marauder_map(frame, background, mask, effect_mask)
        else:
            result = frame
        
        # Apply transition blend
        if self.transition_progress < 1.0:
            result = apply_alpha_blend(result, frame, self.transition_progress)
        
        # Temporal smoothing
        if self.prev_result is not None:
            result = temporal_smooth(result, self.prev_result, factor=0.7)
        
        self.prev_result = result.copy()
        self.prev_mask = mask.copy()
        
        return result
    
    def _render_full_invisibility(self, frame: np.ndarray, background: np.ndarray,
                                  mask: np.ndarray, effect_mask: Optional[np.ndarray] = None) -> np.ndarray:
        """Render full invisibility effect"""
        h, w = frame.shape[:2]
        
        # Ensure background matches frame size
        if background.shape[:2] != (h, w):
            background = cv2.resize(background, (w, h))
        
        # Apply effect mask if provided (for transitions)
        if effect_mask is not None:
            mask = cv2.bitwise_and(mask, effect_mask)
        
        # Smooth mask
        mask = smooth_mask(mask, kernel_size=21)
        
        # Create 3-channel mask
        mask_3ch = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR) / 255.0
        
        # Blend: where mask is 1 (person), show background; where 0, show frame
        result = (background * mask_3ch + frame * (1 - mask_3ch)).astype(np.uint8)
        
        return result
    
    def _render_partial_invisibility(self, frame: np.ndarray, background: np.ndarray,
                                     mask: np.ndarray, body_parts: Optional[dict] = None,
                                     effect_mask: Optional[np.ndarray] = None) -> np.ndarray:
        """Render partial invisibility with different alpha for body parts"""
        h, w = frame.shape[:2]
        
        # Ensure background matches frame size
        if background.shape[:2] != (h, w):
            background = cv2.resize(background, (w, h))
        
        result = frame.copy()
        
        if body_parts is None:
            # Fallback to simple center invisibility
            center_mask = mask.copy()
            # Make edges visible
            kernel = np.ones((50, 50), np.uint8)
            eroded = cv2.erode(center_mask, kernel, iterations=1)
            mask_3ch = cv2.cvtColor(eroded, cv2.COLOR_GRAY2BGR) / 255.0
            result = (background * mask_3ch + frame * (1 - mask_3ch)).astype(np.uint8)
        else:
            # Apply different alpha values for each body part
            alpha_map = np.ones((h, w), dtype=np.float32)
            
            for part, alpha in PARTIAL_INVISIBILITY.items():
                if part in body_parts:
                    part_mask = body_parts[part] / 255.0
                    # Blend alpha values (person parts get their specific alpha)
                    alpha_map = np.where(part_mask > 0.1, alpha, alpha_map)
            
            # Create 3-channel alpha map
            alpha_map_3ch = cv2.cvtColor((alpha_map * 255).astype(np.uint8), 
                                        cv2.COLOR_GRAY2BGR) / 255.0
            
            # Blend frame and background based on alpha map
            result = (frame * alpha_map_3ch + background * (1 - alpha_map_3ch)).astype(np.uint8)
        
        return result
    
    def _render_marauder_map(self, frame: np.ndarray, background: np.ndarray,
                            mask: np.ndarray, effect_mask: Optional[np.ndarray] = None) -> np.ndarray:
        """Render Marauder's Map style outline effect"""
        h, w = frame.shape[:2]
        
        # Ensure background matches frame size
        if background.shape[:2] != (h, w):
            background = cv2.resize(background, (w, h))
        
        # Start with background
        result = background.copy()
        
        # Find contours of the mask
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, 
                                       cv2.CHAIN_APPROX_SIMPLE)
        
        # Draw outline
        color = MARAUDER_MAP['outline_color']
        thickness = MARAUDER_MAP['outline_thickness']
        cv2.drawContours(result, contours, -1, color, thickness)
        
        # Add glow effect
        glow_intensity = MARAUDER_MAP['glow_intensity']
        glow_color = MARAUDER_MAP['glow_color']
        
        # Create glow mask
        glow_mask = np.zeros((h, w), dtype=np.uint8)
        cv2.drawContours(glow_mask, contours, -1, 255, thickness + 10)
        
        # Blur for glow
        glow_mask = cv2.GaussianBlur(glow_mask, (glow_intensity*2+1, 
                                                  glow_intensity*2+1), 0)
        
        # Apply glow
        glow_overlay = np.zeros_like(result)
        glow_overlay[:, :] = glow_color
        glow_mask_3ch = cv2.cvtColor(glow_mask, cv2.COLOR_GRAY2BGR) / 255.0
        result = (result * (1 - glow_mask_3ch * 0.5) + 
                 glow_overlay * glow_mask_3ch * 0.5).astype(np.uint8)
        
        # Add footprint trail effect (simplified version)
        # In full implementation, track positions over time
        
        return result
    
    def get_transition_progress(self) -> float:
        """Get current transition progress (0-1)"""
        return self.transition_progress
    
    def is_transitioning(self) -> bool:
        """Check if currently transitioning"""
        return self.transition_progress != self.transition_target
    
    def reset(self):
        """Reset the engine state"""
        self.prev_result = None
        self.prev_mask = None
        self.transition_progress = 0.0
