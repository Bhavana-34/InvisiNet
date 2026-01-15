"""
Hogwarts-style UI for the invisible cloak application
"""
import cv2
import numpy as np
from typing import Optional, Tuple
import time
from controls.spells import SpellType, get_spell_incantation


class HogwartsUI:
    """
    Magical user interface inspired by Harry Potter
    """
    
    def __init__(self, frame_width: int, frame_height: int):
        """
        Initialize UI
        
        Args:
            frame_width: Width of video frame
            frame_height: Height of video frame
        """
        self.width = frame_width
        self.height = frame_height
        
        # Colors (BGR)
        self.colors = {
            'gold': (0, 215, 255),
            'dark_gold': (0, 150, 200),
            'purple': (226, 43, 138),
            'white': (255, 255, 255),
            'black': (20, 20, 30),
            'brown': (19, 69, 139),
            'green': (0, 255, 0),
            'red': (0, 0, 255)
        }
        
        # Current spell display
        self.current_spell: Optional[SpellType] = None
        self.spell_display_time = 0.0
        self.spell_display_duration = 2.0
        
        # Status messages
        self.status_message = ""
        self.status_time = 0.0
        self.status_duration = 3.0
        
        # FPS tracking
        self.fps = 0
        self.frame_times = []
    
    def draw_header(self, frame: np.ndarray):
        """
        Draw header with title
        
        Args:
            frame: Frame to draw on
        """
        # Semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (self.width, 80), self.colors['black'], -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
        
        # Title
        title = "THE INVISIBLE CLOAK"
        text_size = cv2.getTextSize(title, cv2.FONT_HERSHEY_SCRIPT_COMPLEX, 1.2, 3)[0]
        x = (self.width - text_size[0]) // 2
        
        # Shadow
        cv2.putText(frame, title, (x + 3, 48), cv2.FONT_HERSHEY_SCRIPT_COMPLEX,
                   1.2, self.colors['dark_gold'], 3)
        # Main text
        cv2.putText(frame, title, (x, 45), cv2.FONT_HERSHEY_SCRIPT_COMPLEX,
                   1.2, self.colors['gold'], 3)
        
        # Decorative lines
        cv2.line(frame, (50, 60), (self.width - 50, 60), self.colors['gold'], 2)
        
        # Corner decorations
        self._draw_corner_decoration(frame, (30, 20), size=15)
        self._draw_corner_decoration(frame, (self.width - 30, 20), size=15, flip=True)
    
    def draw_footer(self, frame: np.ndarray, mode: str, energy_level: float):
        """
        Draw footer with status
        
        Args:
            frame: Frame to draw on
            mode: Current invisibility mode
            energy_level: Magic energy level (0-1)
        """
        # Semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, self.height - 60), (self.width, self.height),
                     self.colors['black'], -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
        
        # Mode status
        mode_text = f"Mode: {mode.upper()}"
        cv2.putText(frame, mode_text, (30, self.height - 25),
                   cv2.FONT_HERSHEY_DUPLEX, 0.7, self.colors['gold'], 2)
        
        # FPS
        fps_text = f"FPS: {self.fps}"
        cv2.putText(frame, fps_text, (self.width - 150, self.height - 25),
                   cv2.FONT_HERSHEY_DUPLEX, 0.6, self.colors['white'], 1)
    
    def draw_spell_cast(self, frame: np.ndarray, spell_type: SpellType, dt: float = 0.033):
        """
        Draw spell casting animation
        
        Args:
            frame: Frame to draw on
            spell_type: Type of spell being cast
            dt: Delta time
        """
        if spell_type != self.current_spell:
            self.current_spell = spell_type
            self.spell_display_time = 0.0
        
        self.spell_display_time += dt
        
        if self.spell_display_time > self.spell_display_duration:
            return
        
        # Calculate animation progress
        progress = self.spell_display_time / self.spell_display_duration
        alpha = 1.0 - progress
        
        # Get spell text
        incantation = get_spell_incantation(spell_type)
        
        # Position at center
        text_size = cv2.getTextSize(incantation, cv2.FONT_HERSHEY_SCRIPT_COMPLEX,
                                    2.0, 4)[0]
        x = (self.width - text_size[0]) // 2
        y = self.height // 2
        
        # Pulsing effect
        scale = 1.0 + 0.2 * np.sin(self.spell_display_time * 10)
        
        # Glow effect
        for offset in [(4, 4), (-4, -4), (4, -4), (-4, 4)]:
            glow_x = x + offset[0]
            glow_y = y + offset[1]
            cv2.putText(frame, incantation, (glow_x, glow_y),
                       cv2.FONT_HERSHEY_SCRIPT_COMPLEX, 2.0 * scale,
                       self.colors['purple'], 3)
        
        # Main text
        cv2.putText(frame, incantation, (x, y), cv2.FONT_HERSHEY_SCRIPT_COMPLEX,
                   2.0 * scale, self.colors['gold'], 4)
        
        # Sparkle particles around text
        num_sparkles = 20
        for i in range(num_sparkles):
            angle = (i / num_sparkles) * 2 * np.pi + progress * 4 * np.pi
            radius = 100 + 50 * progress
            px = int(self.width / 2 + radius * np.cos(angle))
            py = int(self.height / 2 + radius * np.sin(angle))
            
            if 0 <= px < self.width and 0 <= py < self.height:
                cv2.circle(frame, (px, py), 3, self.colors['gold'], -1)
    
    def draw_controls_help(self, frame: np.ndarray):
        """
        Draw controls help panel
        
        Args:
            frame: Frame to draw on
        """
        panel_x = 30
        panel_y = 100
        panel_width = 300
        panel_height = 200
        
        # Semi-transparent background
        overlay = frame.copy()
        cv2.rectangle(overlay, (panel_x, panel_y),
                     (panel_x + panel_width, panel_y + panel_height),
                     self.colors['black'], -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Border
        cv2.rectangle(frame, (panel_x, panel_y),
                     (panel_x + panel_width, panel_y + panel_height),
                     self.colors['gold'], 2)
        
        # Title
        cv2.putText(frame, "SPELLS", (panel_x + 10, panel_y + 30),
                   cv2.FONT_HERSHEY_SCRIPT_COMPLEX, 0.8, self.colors['gold'], 2)
        
        # Controls
        controls = [
            ("D", "Disillusionment"),
            ("F", "Finite"),
            ("R", "Revelio"),
            ("M", "Marauder's Map"),
            ("H", "Hide/Show Help"),
            ("Q", "Quit")
        ]
        
        y_offset = 60
        for key, action in controls:
            # Key
            cv2.putText(frame, f"[{key}]", (panel_x + 15, panel_y + y_offset),
                       cv2.FONT_HERSHEY_DUPLEX, 0.5, self.colors['gold'], 1)
            # Action
            cv2.putText(frame, action, (panel_x + 60, panel_y + y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['white'], 1)
            y_offset += 25
    
    def draw_status_message(self, frame: np.ndarray, dt: float = 0.033):
        """
        Draw temporary status message
        
        Args:
            frame: Frame to draw on
            dt: Delta time
        """
        if not self.status_message:
            return
        
        self.status_time += dt
        
        if self.status_time > self.status_duration:
            self.status_message = ""
            return
        
        # Position at top center
        text_size = cv2.getTextSize(self.status_message, cv2.FONT_HERSHEY_DUPLEX,
                                    0.8, 2)[0]
        x = (self.width - text_size[0]) // 2
        y = 120
        
        # Background
        padding = 10
        overlay = frame.copy()
        cv2.rectangle(overlay, (x - padding, y - text_size[1] - padding),
                     (x + text_size[0] + padding, y + padding),
                     self.colors['black'], -1)
        cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)
        
        # Text
        cv2.putText(frame, self.status_message, (x, y),
                   cv2.FONT_HERSHEY_DUPLEX, 0.8, self.colors['gold'], 2)
    
    def show_status(self, message: str):
        """
        Show a status message
        
        Args:
            message: Message to display
        """
        self.status_message = message
        self.status_time = 0.0
    
    def update_fps(self, dt: float):
        """
        Update FPS counter
        
        Args:
            dt: Delta time
        """
        self.frame_times.append(dt)
        
        # Keep only last 30 frames
        if len(self.frame_times) > 30:
            self.frame_times.pop(0)
        
        # Calculate average FPS
        if self.frame_times:
            avg_time = sum(self.frame_times) / len(self.frame_times)
            self.fps = int(1.0 / avg_time) if avg_time > 0 else 0
    
    def _draw_corner_decoration(self, frame: np.ndarray, pos: Tuple[int, int],
                               size: int = 15, flip: bool = False):
        """
        Draw decorative corner element
        
        Args:
            frame: Frame to draw on
            pos: Position (x, y)
            size: Size of decoration
            flip: Whether to flip horizontally
        """
        x, y = pos
        
        if flip:
            # Flipped corner
            cv2.line(frame, (x, y), (x - size, y), self.colors['gold'], 2)
            cv2.line(frame, (x, y), (x, y + size), self.colors['gold'], 2)
        else:
            # Normal corner
            cv2.line(frame, (x, y), (x + size, y), self.colors['gold'], 2)
            cv2.line(frame, (x, y), (x, y + size), self.colors['gold'], 2)
    
    def draw_frame(self, frame: np.ndarray, mode: str, energy_level: float,
                  show_help: bool = False, active_spell: Optional[SpellType] = None,
                  dt: float = 0.033) -> np.ndarray:
        """
        Draw complete UI frame
        
        Args:
            frame: Input frame
            mode: Current mode
            energy_level: Magic energy level
            show_help: Whether to show help panel
            active_spell: Currently active spell
            dt: Delta time
        
        Returns:
            Frame with UI drawn
        """
        # Update FPS
        self.update_fps(dt)
        
        # Draw UI elements
        self.draw_header(frame)
        self.draw_footer(frame, mode, energy_level)
        
        if show_help:
            self.draw_controls_help(frame)
        
        if active_spell:
            self.draw_spell_cast(frame, active_spell, dt)
        
        self.draw_status_message(frame, dt)
        
        return frame
