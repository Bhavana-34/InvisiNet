
import cv2
import numpy as np
from typing import Tuple, Optional


def apply_alpha_blend(foreground: np.ndarray, background: np.ndarray, 
                      alpha: float) -> np.ndarray:
    """
    Blend foreground and background with alpha transparency
    
    Args:
        foreground: Foreground image
        background: Background image
        alpha: Alpha value (0-1)
    
    Returns:
        Blended image
    """
    return cv2.addWeighted(foreground, alpha, background, 1 - alpha, 0)


def create_glow_effect(image: np.ndarray, intensity: int = 30, 
                       color: Tuple[int, int, int] = (255, 215, 0)) -> np.ndarray:
    """
    Create a glowing effect around edges
    
    Args:
        image: Input image
        intensity: Glow intensity
        color: Glow color (BGR)
    
    Returns:
        Image with glow effect
    """
    # Create glow kernel
    kernel_size = intensity * 2 + 1
    blurred = cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
    
    # Apply color tint
    glow = np.zeros_like(image)
    glow[:, :] = color
    glow = cv2.bitwise_and(glow, blurred)
    
    # Blend with original
    result = cv2.addWeighted(image, 1.0, glow, 0.5, 0)
    return result


def calculate_movement(prev_frame: Optional[np.ndarray], 
                       curr_frame: np.ndarray) -> float:
    """
    Calculate amount of movement between frames
    
    Args:
        prev_frame: Previous frame
        curr_frame: Current frame
    
    Returns:
        Movement score
    """
    if prev_frame is None:
        return 0.0
    
    # Convert to grayscale
    prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
    curr_gray = cv2.cvtColor(curr_frame, cv2.COLOR_BGR2GRAY)
    
    # Calculate absolute difference
    diff = cv2.absdiff(prev_gray, curr_gray)
    
    # Return mean difference
    return np.mean(diff)


def draw_magic_text(frame: np.ndarray, text: str, position: Tuple[int, int],
                   color: Tuple[int, int, int] = (255, 215, 0),
                   font_scale: float = 1.0, thickness: int = 2) -> np.ndarray:
    """
    Draw text with magical glow effect
    
    Args:
        frame: Input frame
        text: Text to draw
        position: (x, y) position
        color: Text color (BGR)
        font_scale: Font scale
        thickness: Text thickness
    
    Returns:
        Frame with text
    """
    font = cv2.FONT_HERSHEY_SCRIPT_COMPLEX
    
    # Draw glow (shadow)
    for offset in [(2, 2), (-2, -2), (2, -2), (-2, 2)]:
        glow_pos = (position[0] + offset[0], position[1] + offset[1])
        cv2.putText(frame, text, glow_pos, font, font_scale, 
                   (color[0]//2, color[1]//2, color[2]//2), thickness + 1)
    
    # Draw main text
    cv2.putText(frame, text, position, font, font_scale, color, thickness)
    
    return frame


def smooth_mask(mask: np.ndarray, kernel_size: int = 15) -> np.ndarray:
    """
    Smooth mask edges for better blending
    
    Args:
        mask: Binary mask
        kernel_size: Size of smoothing kernel
    
    Returns:
        Smoothed mask
    """
    # Apply Gaussian blur
    mask_float = mask.astype(np.float32) / 255.0
    smoothed = cv2.GaussianBlur(mask_float, (kernel_size, kernel_size), 0)
    
    return (smoothed * 255).astype(np.uint8)


def calculate_lighting_condition(frame: np.ndarray) -> str:
    """
    Determine lighting condition of the scene
    
    Args:
        frame: Input frame
    
    Returns:
        'dark', 'normal', or 'bright'
    """
    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Calculate mean brightness
    brightness = np.mean(gray)
    
    if brightness < 80:
        return 'dark'
    elif brightness > 180:
        return 'bright'
    else:
        return 'normal'


def create_ripple_effect(shape: Tuple[int, int], center: Tuple[int, int],
                        radius: float, intensity: float) -> np.ndarray:
    """
    Create a ripple effect mask
    
    Args:
        shape: Image shape (height, width)
        center: Ripple center (x, y)
        radius: Current ripple radius
        intensity: Ripple intensity (0-1)
    
    Returns:
        Ripple mask
    """
    h, w = shape
    y, x = np.ogrid[:h, :w]
    
    # Calculate distance from center
    dist = np.sqrt((x - center[0])**2 + (y - center[1])**2)
    
    # Create ripple pattern
    ripple = np.sin((dist - radius) * 0.5) * intensity
    ripple = np.clip(ripple, 0, 1)
    
    # Apply falloff
    falloff = np.exp(-((dist - radius) ** 2) / (2 * 50 ** 2))
    ripple *= falloff
    
    return (ripple * 255).astype(np.uint8)


def temporal_smooth(current: np.ndarray, previous: np.ndarray, 
                   factor: float = 0.8) -> np.ndarray:
    """
    Apply temporal smoothing between frames
    
    Args:
        current: Current frame/mask
        previous: Previous frame/mask
        factor: Smoothing factor (0-1, higher = more smoothing)
    
    Returns:
        Smoothed result
    """
    if previous is None:
        return current
    
    return cv2.addWeighted(previous, factor, current, 1 - factor, 0)


def resize_maintain_aspect(image: np.ndarray, target_width: int, 
                          target_height: int) -> np.ndarray:
    """
    Resize image while maintaining aspect ratio
    
    Args:
        image: Input image
        target_width: Target width
        target_height: Target height
    
    Returns:
        Resized image
    """
    h, w = image.shape[:2]
    aspect = w / h
    target_aspect = target_width / target_height
    
    if aspect > target_aspect:
        new_w = target_width
        new_h = int(target_width / aspect)
    else:
        new_h = target_height
        new_w = int(target_height * aspect)
    
    return cv2.resize(image, (new_w, new_h))
