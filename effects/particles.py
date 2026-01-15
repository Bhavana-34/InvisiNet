"""
Magical particle effects (sparkles, dust, etc.)
"""
import cv2
import numpy as np
from typing import List, Tuple
import random


class Particle:
    """Single magic particle"""
    
    def __init__(self, x: int, y: int, lifetime: float = 1.0):
        self.x = float(x)
        self.y = float(y)
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-3, -1)
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = random.randint(2, 6)
        self.color = (
            random.randint(200, 255),
            random.randint(150, 255),
            random.randint(100, 200)
        )
    
    def update(self, dt: float = 0.033):
        """Update particle position and lifetime"""
        self.x += self.vx
        self.y += self.vy
        self.lifetime -= dt
        
        # Add gravity
        self.vy += 0.1
        
        return self.lifetime > 0
    
    def draw(self, frame: np.ndarray):
        """Draw particle on frame"""
        alpha = self.lifetime / self.max_lifetime
        intensity = int(alpha * 255)
        
        x, y = int(self.x), int(self.y)
        
        if 0 <= x < frame.shape[1] and 0 <= y < frame.shape[0]:
            # Draw glow
            cv2.circle(frame, (x, y), self.size + 2, 
                      (self.color[0]//3, self.color[1]//3, self.color[2]//3), -1)
            # Draw core
            cv2.circle(frame, (x, y), self.size, self.color, -1)


class ParticleSystem:
    """Manages magic particle effects"""
    
    def __init__(self, max_particles: int = 200):
        self.particles: List[Particle] = []
        self.max_particles = max_particles
    
    def emit(self, x: int, y: int, count: int = 10, lifetime: float = 1.0):
        """
        Emit particles from a point
        
        Args:
            x: X position
            y: Y position
            count: Number of particles to emit
            lifetime: Particle lifetime in seconds
        """
        for _ in range(count):
            if len(self.particles) < self.max_particles:
                self.particles.append(Particle(x, y, lifetime))
    
    def emit_from_mask(self, mask: np.ndarray, density: int = 50, 
                      lifetime: float = 1.0):
        """
        Emit particles from mask edges
        
        Args:
            mask: Binary mask
            density: Number of particles to emit
            lifetime: Particle lifetime
        """
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, 
                                       cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return
        
        # Sample points from contours
        all_points = []
        for contour in contours:
            all_points.extend(contour.squeeze().tolist())
        
        if not all_points:
            return
        
        # Emit particles at sampled points
        sampled = random.sample(all_points, min(density, len(all_points)))
        for point in sampled:
            if isinstance(point, list) and len(point) == 2:
                self.emit(point[0], point[1], count=1, lifetime=lifetime)
    
    def update(self, dt: float = 0.033):
        """Update all particles"""
        self.particles = [p for p in self.particles if p.update(dt)]
    
    def draw(self, frame: np.ndarray):
        """Draw all particles"""
        for particle in self.particles:
            particle.draw(frame)
    
    def clear(self):
        """Remove all particles"""
        self.particles.clear()


class SparkleEffect:
    """Sparkle/glitter effect for transitions"""
    
    def __init__(self):
        self.particle_system = ParticleSystem(max_particles=500)
        self.active = False
        self.duration = 0.0
        self.max_duration = 2.0
    
    def start(self, duration: float = 2.0):
        """Start sparkle effect"""
        self.active = True
        self.duration = 0.0
        self.max_duration = duration
        self.particle_system.clear()
    
    def update_and_draw(self, frame: np.ndarray, mask: np.ndarray, 
                       dt: float = 0.033) -> np.ndarray:
        """
        Update and draw sparkle effect
        
        Args:
            frame: Input frame
            mask: Person mask
            dt: Delta time
        
        Returns:
            Frame with sparkles
        """
        if not self.active:
            return frame
        
        self.duration += dt
        
        # Emit new particles
        if self.duration < self.max_duration:
            progress = self.duration / self.max_duration
            emission_rate = int(50 * (1 - progress))
            self.particle_system.emit_from_mask(mask, density=emission_rate, 
                                               lifetime=1.5)
        
        # Update particles
        self.particle_system.update(dt)
        
        # Draw particles
        result = frame.copy()
        self.particle_system.draw(result)
        
        # Stop if done
        if self.duration >= self.max_duration and len(self.particle_system.particles) == 0:
            self.active = False
        
        return result


class MagicTrail:
    """Magic trail effect that follows movement"""
    
    def __init__(self, max_length: int = 15, fade_rate: float = 0.9):
        self.trail_frames: List[np.ndarray] = []
        self.max_length = max_length
        self.fade_rate = fade_rate
    
    def add_frame(self, mask: np.ndarray):
        """
        Add a frame to the trail
        
        Args:
            mask: Person mask for this frame
        """
        self.trail_frames.append(mask.copy())
        
        # Keep only recent frames
        if len(self.trail_frames) > self.max_length:
            self.trail_frames.pop(0)
    
    def draw(self, frame: np.ndarray) -> np.ndarray:
        """
        Draw the magic trail
        
        Args:
            frame: Input frame
        
        Returns:
            Frame with trail effect
        """
        if not self.trail_frames:
            return frame
        
        result = frame.copy()
        
        # Draw each trail frame with decreasing opacity
        for i, trail_mask in enumerate(self.trail_frames):
            # Calculate opacity based on age
            age_factor = (i + 1) / len(self.trail_frames)
            opacity = age_factor * 0.3
            
            # Create colored overlay
            trail_color = np.zeros_like(frame)
            trail_color[:, :] = (255, 215, 0)  # Gold color
            
            # Apply mask
            trail_mask_3ch = cv2.cvtColor(trail_mask, cv2.COLOR_GRAY2BGR) / 255.0
            trail_overlay = trail_color * trail_mask_3ch
            
            # Blend with result
            result = cv2.addWeighted(result, 1.0, 
                                    trail_overlay.astype(np.uint8), opacity, 0)
        
        return result
    
    def clear(self):
        """Clear the trail"""
        self.trail_frames.clear()
