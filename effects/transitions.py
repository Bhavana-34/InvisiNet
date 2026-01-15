"""
Magical transition effects (ripple, dissolve, etc.)
"""
import cv2
import numpy as np
from typing import Optional
import math


class TransitionEffect:
    """Base class for transition effects"""
    
    def __init__(self, duration: float = 2.0):
        self.duration = duration
        self.elapsed = 0.0
        self.active = False
    
    def start(self):
        """Start the transition"""
        self.active = True
        self.elapsed = 0.0
    
    def update(self, dt: float = 0.033) -> float:
        """
        Update transition progress
        
        Args:
            dt: Delta time
        
        Returns:
            Progress (0-1)
        """
        if not self.active:
            return 0.0
        
        self.elapsed += dt
        progress = min(self.elapsed / self.duration, 1.0)
        
        if progress >= 1.0:
            self.active = False
        
        return progress
    
    def apply(self, mask: np.ndarray, progress: float) -> np.ndarray:
        """
        Apply transition effect to mask
        
        Args:
            mask: Input mask
            progress: Transition progress (0-1)
        
        Returns:
            Modified mask
        """
        raise NotImplementedError


class RippleTransition(TransitionEffect):
    """Ripple wave transition effect"""
    
    def __init__(self, duration: float = 1.5, waves: int = 3):
        super().__init__(duration)
        self.waves = waves
        self.center: Optional[tuple] = None
    
    def apply(self, mask: np.ndarray, progress: float) -> np.ndarray:
        """Apply ripple effect"""
        h, w = mask.shape[:2]
        
        # Find center of mask if not set
        if self.center is None:
            moments = cv2.moments(mask)
            if moments['m00'] != 0:
                cx = int(moments['m10'] / moments['m00'])
                cy = int(moments['m01'] / moments['m00'])
                self.center = (cx, cy)
            else:
                self.center = (w // 2, h // 2)
        
        # Create distance map from center
        y, x = np.ogrid[:h, :w]
        dist = np.sqrt((x - self.center[0])**2 + (y - self.center[1])**2)
        
        # Maximum distance
        max_dist = np.sqrt(w**2 + h**2) / 2
        
        # Create ripple pattern
        ripple_radius = progress * max_dist * 1.5
        
        # Multiple wave fronts
        ripple_mask = np.zeros_like(mask, dtype=np.float32)
        for i in range(self.waves):
            wave_offset = i * (max_dist / self.waves)
            wave = np.abs(dist - (ripple_radius - wave_offset))
            wave = np.exp(-wave / 20.0)
            ripple_mask = np.maximum(ripple_mask, wave)
        
        # Apply threshold
        ripple_mask = (dist <= ripple_radius).astype(np.float32)
        
        # Blend with original mask
        result = (mask / 255.0 * ripple_mask * 255).astype(np.uint8)
        
        return result
    
    def start(self):
        """Reset center on start"""
        super().start()
        self.center = None


class DissolveTransition(TransitionEffect):
    """Pixel dissolve transition"""
    
    def __init__(self, duration: float = 2.0, block_size: int = 8):
        super().__init__(duration)
        self.block_size = block_size
        self.noise_map: Optional[np.ndarray] = None
    
    def apply(self, mask: np.ndarray, progress: float) -> np.ndarray:
        """Apply dissolve effect"""
        h, w = mask.shape[:2]
        
        # Generate noise map if not exists
        if self.noise_map is None or self.noise_map.shape[:2] != (h, w):
            # Create block-based noise
            block_h = h // self.block_size
            block_w = w // self.block_size
            small_noise = np.random.rand(block_h, block_w)
            self.noise_map = cv2.resize(small_noise, (w, h), 
                                       interpolation=cv2.INTER_NEAREST)
        
        # Threshold based on progress
        dissolve_mask = (self.noise_map < progress).astype(np.uint8) * 255
        
        # Apply to mask
        result = cv2.bitwise_and(mask, dissolve_mask)
        
        return result
    
    def start(self):
        """Reset noise map on start"""
        super().start()
        self.noise_map = None


class SmokeTransition(TransitionEffect):
    """Smoke/mist transition effect"""
    
    def __init__(self, duration: float = 2.0):
        super().__init__(duration)
        self.noise_offset = 0.0
    
    def apply(self, mask: np.ndarray, progress: float) -> np.ndarray:
        """Apply smoke effect"""
        h, w = mask.shape[:2]
        
        # Create flowing noise
        self.noise_offset += 0.1
        
        # Generate Perlin-like noise (simplified)
        noise = np.zeros((h, w), dtype=np.float32)
        
        for scale in [32, 16, 8]:
            small_h = h // scale
            small_w = w // scale
            small_noise = np.random.rand(small_h, small_w)
            upscaled = cv2.resize(small_noise, (w, h), 
                                 interpolation=cv2.INTER_LINEAR)
            noise += upscaled / scale
        
        # Normalize
        noise = (noise - noise.min()) / (noise.max() - noise.min())
        
        # Apply vertical gradient (smoke rises)
        y_gradient = np.linspace(progress, progress + 0.5, h)
        y_gradient = np.tile(y_gradient[:, np.newaxis], (1, w))
        
        # Combine
        smoke_mask = ((noise + y_gradient) / 2 > 0.5).astype(np.uint8) * 255
        
        # Apply to mask
        result = cv2.bitwise_and(mask, smoke_mask)
        
        # Blur for smoothness
        result = cv2.GaussianBlur(result, (15, 15), 0)
        
        return result


class ShimmerTransition(TransitionEffect):
    """Shimmer/glitter fade transition"""
    
    def __init__(self, duration: float = 2.0):
        super().__init__(duration)
    
    def apply(self, mask: np.ndarray, progress: float) -> np.ndarray:
        """Apply shimmer effect"""
        h, w = mask.shape[:2]
        
        # Create random shimmer pattern
        shimmer = np.random.rand(h, w)
        
        # Apply sine wave for temporal shimmer
        time_factor = math.sin(self.elapsed * 10) * 0.2 + 0.8
        
        # Threshold based on progress with shimmer
        threshold = progress * time_factor
        shimmer_mask = (shimmer < threshold).astype(np.uint8) * 255
        
        # Apply to mask
        result = cv2.bitwise_and(mask, shimmer_mask)
        
        # Slight blur for magic feel
        result = cv2.GaussianBlur(result, (5, 5), 0)
        
        return result


class TransitionManager:
    """Manages multiple transition effects"""
    
    def __init__(self):
        self.transitions = {
            'ripple': RippleTransition(duration=1.5),
            'dissolve': DissolveTransition(duration=2.0),
            'smoke': SmokeTransition(duration=2.0),
            'shimmer': ShimmerTransition(duration=1.5)
        }
        self.current_transition: Optional[str] = None
        self.reverse = False
    
    def start_transition(self, transition_type: str, reverse: bool = False):
        """
        Start a transition effect
        
        Args:
            transition_type: Type of transition ('ripple', 'dissolve', etc.)
            reverse: If True, reverse the effect (appearing instead of disappearing)
        """
        if transition_type in self.transitions:
            self.current_transition = transition_type
            self.reverse = reverse
            self.transitions[transition_type].start()
    
    def update_and_apply(self, mask: np.ndarray, dt: float = 0.033) -> np.ndarray:
        """
        Update and apply current transition
        
        Args:
            mask: Input mask
            dt: Delta time
        
        Returns:
            Modified mask with transition applied
        """
        if self.current_transition is None:
            return mask
        
        transition = self.transitions[self.current_transition]
        
        if not transition.active:
            return mask
        
        # Update progress
        progress = transition.update(dt)
        
        # Reverse if needed
        if self.reverse:
            progress = 1.0 - progress
        
        # Apply transition
        result = transition.apply(mask, progress)
        
        return result
    
    def is_active(self) -> bool:
        """Check if any transition is active"""
        if self.current_transition is None:
            return False
        return self.transitions[self.current_transition].active
    
    def stop(self):
        """Stop current transition"""
        self.current_transition = None
