"""
Shader-like visual effects
"""
import cv2
import numpy as np


def apply_edge_glow(frame: np.ndarray, mask: np.ndarray, 
                   color: tuple = (255, 215, 0), intensity: int = 20) -> np.ndarray:
    """
    Apply glowing edge effect
    
    Args:
        frame: Input frame
        mask: Person mask
        color: Glow color (BGR)
        intensity: Glow intensity
    
    Returns:
        Frame with edge glow
    """
    # Find edges
    edges = cv2.Canny(mask, 50, 150)
    
    # Dilate edges for glow
    kernel = np.ones((intensity, intensity), np.uint8)
    glow_mask = cv2.dilate(edges, kernel, iterations=1)
    
    # Blur for smooth glow
    glow_mask = cv2.GaussianBlur(glow_mask, (intensity*2+1, intensity*2+1), 0)
    
    # Create colored glow
    glow_overlay = np.zeros_like(frame)
    glow_overlay[:, :] = color
    
    # Apply glow
    glow_mask_3ch = cv2.cvtColor(glow_mask, cv2.COLOR_GRAY2BGR) / 255.0
    result = cv2.addWeighted(frame, 1.0, 
                            (glow_overlay * glow_mask_3ch).astype(np.uint8), 
                            0.7, 0)
    
    return result


def apply_chromatic_aberration(frame: np.ndarray, offset: int = 5) -> np.ndarray:
    """
    Apply chromatic aberration effect
    
    Args:
        frame: Input frame
        offset: Pixel offset for color channels
    
    Returns:
        Frame with chromatic aberration
    """
    h, w = frame.shape[:2]
    
    # Split channels
    b, g, r = cv2.split(frame)
    
    # Shift red channel
    M_r = np.float32([[1, 0, offset], [0, 1, 0]])
    r = cv2.warpAffine(r, M_r, (w, h))
    
    # Shift blue channel
    M_b = np.float32([[1, 0, -offset], [0, 1, 0]])
    b = cv2.warpAffine(b, M_b, (w, h))
    
    # Merge channels
    result = cv2.merge([b, g, r])
    
    return result


def apply_distortion(frame: np.ndarray, mask: np.ndarray, 
                    strength: float = 10.0) -> np.ndarray:
    """
    Apply wave distortion effect around person
    
    Args:
        frame: Input frame
        mask: Person mask
        strength: Distortion strength
    
    Returns:
        Distorted frame
    """
    h, w = frame.shape[:2]
    
    # Create coordinate maps
    map_x = np.zeros((h, w), dtype=np.float32)
    map_y = np.zeros((h, w), dtype=np.float32)
    
    # Distance from mask edges
    dist_transform = cv2.distanceTransform(255 - mask, cv2.DIST_L2, 5)
    dist_transform = np.clip(dist_transform / 50.0, 0, 1)
    
    for i in range(h):
        for j in range(w):
            # Apply wave distortion
            offset_x = strength * np.sin(i * 0.1) * dist_transform[i, j]
            offset_y = strength * np.cos(j * 0.1) * dist_transform[i, j]
            
            map_x[i, j] = j + offset_x
            map_y[i, j] = i + offset_y
    
    # Apply remap
    result = cv2.remap(frame, map_x, map_y, cv2.INTER_LINEAR)
    
    return result


def apply_energy_field(frame: np.ndarray, mask: np.ndarray, 
                      time: float = 0.0) -> np.ndarray:
    """
    Apply animated energy field effect
    
    Args:
        frame: Input frame
        mask: Person mask
        time: Time value for animation
    
    Returns:
        Frame with energy field
    """
    h, w = frame.shape[:2]
    
    # Find mask edges
    edges = cv2.Canny(mask, 50, 150)
    
    # Create energy pattern
    y, x = np.ogrid[:h, :w]
    pattern = np.sin(x * 0.1 + time) * np.cos(y * 0.1 + time)
    pattern = ((pattern + 1) / 2 * 255).astype(np.uint8)
    
    # Apply pattern to edges
    energy_mask = cv2.bitwise_and(pattern, edges)
    
    # Blur for glow
    energy_mask = cv2.GaussianBlur(energy_mask, (15, 15), 0)
    
    # Create colored energy
    energy_color = np.zeros_like(frame)
    energy_color[:, :, 0] = 255  # Blue
    energy_color[:, :, 1] = 100  # Green
    energy_color[:, :, 2] = 255  # Red (creates purple/pink)
    
    # Apply energy overlay
    energy_mask_3ch = cv2.cvtColor(energy_mask, cv2.COLOR_GRAY2BGR) / 255.0
    result = frame + (energy_color * energy_mask_3ch * 0.5).astype(np.uint8)
    result = np.clip(result, 0, 255).astype(np.uint8)
    
    return result


def apply_magic_aura(frame: np.ndarray, mask: np.ndarray, 
                    color: tuple = (138, 43, 226)) -> np.ndarray:
    """
    Apply magic aura effect around person
    
    Args:
        frame: Input frame
        mask: Person mask
        color: Aura color (BGR)
    
    Returns:
        Frame with magic aura
    """
    # Create expanded mask for aura
    kernel = np.ones((20, 20), np.uint8)
    expanded_mask = cv2.dilate(mask, kernel, iterations=1)
    
    # Get aura region (expanded - original)
    aura_mask = cv2.subtract(expanded_mask, mask)
    
    # Blur aura
    aura_mask = cv2.GaussianBlur(aura_mask, (31, 31), 0)
    
    # Create colored aura
    aura_overlay = np.zeros_like(frame)
    aura_overlay[:, :] = color
    
    # Apply aura
    aura_mask_3ch = cv2.cvtColor(aura_mask, cv2.COLOR_GRAY2BGR) / 255.0
    result = cv2.addWeighted(frame, 1.0,
                            (aura_overlay * aura_mask_3ch).astype(np.uint8),
                            0.6, 0)
    
    return result


def apply_pixelation(frame: np.ndarray, mask: np.ndarray, 
                    block_size: int = 10) -> np.ndarray:
    """
    Apply pixelation effect to masked region
    
    Args:
        frame: Input frame
        mask: Person mask
        block_size: Size of pixel blocks
    
    Returns:
        Pixelated frame
    """
    h, w = frame.shape[:2]
    
    # Extract person region
    person = cv2.bitwise_and(frame, frame, mask=mask)
    
    # Downscale
    small = cv2.resize(person, (w // block_size, h // block_size), 
                      interpolation=cv2.INTER_LINEAR)
    
    # Upscale with nearest neighbor
    pixelated = cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
    
    # Blend back
    mask_3ch = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR) / 255.0
    result = (pixelated * mask_3ch + frame * (1 - mask_3ch)).astype(np.uint8)
    
    return result
