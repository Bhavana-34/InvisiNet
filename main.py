"""
Main application entry point
Invisible Cloak - AI Magic System
"""
import cv2
import numpy as np
import time
from typing import Optional

# Core modules
from core.background import BackgroundCapture
from core.segmentation import PersonSegmentation
from core.cloak_engine import CloakEngine

# Effects
from effects.transitions import TransitionManager
from effects.particles import SparkleEffect, MagicTrail
from effects.shaders import apply_edge_glow, apply_magic_aura

# Controls
from controls.gesture import GestureRecognizer, Gesture
from controls.spells import SpellBook, SpellType, SpellBindings

# UI
from ui.interface import HogwartsUI
from ui.magic_meter import MagicMeter, CloakQuality

# Config
from utils.config import (
    CAMERA_WIDTH, CAMERA_HEIGHT, CAMERA_FPS,
    INVISIBILITY_MODES, MAGIC_METER, BACKGROUND_CAPTURE
)
from utils.helpers import calculate_lighting_condition


class InvisibleCloakApp:
    """
    Main application class for Invisible Cloak
    """
    
    def __init__(self):
        """Initialize the application"""
        print("🪄 Initializing Invisible Cloak...")
        
        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, CAMERA_FPS)
        
        if not self.cap.isOpened():
            raise Exception("❌ Could not open camera!")
        
        print("✅ Camera initialized")
        
        # Get actual frame size
        ret, frame = self.cap.read()
        if not ret:
            raise Exception("❌ Could not read from camera!")
        
        self.frame_height, self.frame_width = frame.shape[:2]
        
        # Initialize core components
        self.background_capture = BackgroundCapture(
            num_frames=BACKGROUND_CAPTURE['num_frames']
        )
        self.segmentation = PersonSegmentation()
        self.cloak_engine = CloakEngine()
        
        # Initialize effects
        self.transition_manager = TransitionManager()
        self.sparkle_effect = SparkleEffect()
        self.magic_trail = MagicTrail()
        
        # Initialize controls
        self.gesture_recognizer = GestureRecognizer()
        self.spell_book = SpellBook()
        self.spell_bindings = SpellBindings()
        
        # Initialize UI
        self.ui = HogwartsUI(self.frame_width, self.frame_height)
        self.magic_meter = MagicMeter(
            max_energy=MAGIC_METER['max_energy'],
            depletion_rate_moving=MAGIC_METER['depletion_rate_moving'],
            depletion_rate_still=MAGIC_METER['depletion_rate_still'],
            regeneration_rate=MAGIC_METER['regeneration_rate'],
            movement_threshold=MAGIC_METER['movement_threshold']
        )
        self.cloak_quality = CloakQuality(self.magic_meter)
        
        # Application state
        self.background: Optional[np.ndarray] = None
        self.running = False
        self.show_help = True
        self.show_gesture_debug = False
        self.current_mode = "OFF"
        self.frame_count = 0
        
        # Timing
        self.last_time = time.time()
        self.dt = 0.033
        
        print("✅ All systems initialized!")
        print("\n🎬 Ready to capture background...")
    
    def capture_background(self):
        """Capture background for invisibility effect"""
        self.background = self.background_capture.capture(
            self.cap, 
            countdown=BACKGROUND_CAPTURE['countdown']
        )
        # Pass background to segmentation module
        self.segmentation.set_background(self.background)
    
    def process_input(self, key: int):
        """
        Process keyboard input
        
        Args:
            key: Key code
        """
        if key == -1:
            return
        
        # Quit
        if key == ord('q') or key == ord('Q'):
            self.running = False
            return
        
        # Toggle help
        if key == ord('h') or key == ord('H'):
            self.show_help = not self.show_help
            return
        
        # Toggle gesture debug
        if key == ord('g') or key == ord('G'):
            self.show_gesture_debug = not self.show_gesture_debug
            return
        
        # Toggle Marauder's Map mode
        if key == ord('m') or key == ord('M'):
            if self.current_mode == "MARAUDER":
                self.cloak_engine.deactivate()
                self.current_mode = "OFF"
                self.ui.show_status("Marauder's Map Closed")
            else:
                self.cloak_engine.activate(INVISIBILITY_MODES['MARAUDER'])
                self.current_mode = "MARAUDER"
                self.ui.show_status("Marauder's Map Active!")
                self.transition_manager.start_transition('shimmer')
            return
        
        # Check spell bindings
        spell_type = self.spell_bindings.get_spell_from_key(key)
        if spell_type:
            self._cast_spell(spell_type)
    
    def process_gestures(self):
        """Process gesture input"""
        ret, frame = self.cap.read()
        if not ret:
            return
        
        gesture, confidence, is_confirmed = self.gesture_recognizer.recognize(frame, self.dt)
        
        if is_confirmed:
            spell_type = self.spell_bindings.get_spell_from_gesture(gesture.value)
            if spell_type:
                self._cast_spell(spell_type)
    
    def _cast_spell(self, spell_type: SpellType):
        """
        Cast a spell
        
        Args:
            spell_type: Type of spell to cast
        """
        # Check if spell can be cast
        if not self.spell_book.cast_spell(spell_type):
            self.ui.show_status("Spell on cooldown!")
            return
        
        # Handle spell effects
        if spell_type == SpellType.DISILLUSIONMENT:
            if not self.magic_meter.can_use_cloak():
                self.ui.show_status("Not enough magic energy!")
                return
            
            self.cloak_engine.activate(INVISIBILITY_MODES['FULL'])
            self.current_mode = "FULL"
            self.transition_manager.start_transition('ripple')
            self.sparkle_effect.start(duration=2.0)
        
        elif spell_type == SpellType.FINITE:
            self.cloak_engine.deactivate()
            self.current_mode = "OFF"
            self.transition_manager.start_transition('dissolve', reverse=True)
        
        elif spell_type == SpellType.REVELIO:
            self.cloak_engine.activate(INVISIBILITY_MODES['PARTIAL'])
            self.current_mode = "PARTIAL"
            self.transition_manager.start_transition('shimmer')
        
        elif spell_type == SpellType.LUMOS:
            # Trigger special glow effect
            self.ui.show_status("Lumos - Creating light!")
    
    def process_frame(self, frame: np.ndarray) -> np.ndarray:
        """
        Process a single frame
        
        Args:
            frame: Input frame
        
        Returns:
            Processed frame
        """
        # Update magic meter
        self.magic_meter.update(frame, self.cloak_engine.is_active)
        
        # Segment person
        mask = self.segmentation.segment(frame)
        
        # Get body parts if in partial mode
        body_parts = None
        if self.current_mode == "PARTIAL":
            body_parts = self.segmentation.get_body_parts(frame)
        
        # Apply transition effects to mask
        if self.transition_manager.is_active():
            mask = self.transition_manager.update_and_apply(mask, self.dt)
        
        # Apply cloak effect with energy-based quality
        if self.cloak_engine.is_active:
            # Adjust effect based on magic energy
            energy_alpha = self.cloak_quality.get_alpha()
            
            # Check for flicker
            if self.cloak_quality.should_flicker(self.frame_count):
                energy_alpha *= 0.5  # Reduce invisibility during flicker
            
            # Render cloak effect
            result = self.cloak_engine.render(
                frame, self.background, mask, body_parts
            )
            
            # Blend based on energy level
            if energy_alpha < 1.0:
                result = cv2.addWeighted(result, energy_alpha, frame, 1 - energy_alpha, 0)
        else:
            result = frame
        
        # Apply sparkle effects
        if self.sparkle_effect.active:
            result = self.sparkle_effect.update_and_draw(result, mask, self.dt)
        
        # Apply magic trail for moving cloak
        if self.cloak_engine.is_active and self.magic_meter.is_moving:
            self.magic_trail.add_frame(mask)
            result = self.magic_trail.draw(result)
        else:
            self.magic_trail.clear()
        
        # Apply additional visual effects based on mode
        if self.current_mode == "MARAUDER":
            result = apply_edge_glow(result, mask, color=(255, 215, 0), intensity=20)
        
        # Apply magic aura effect in low energy
        if self.cloak_engine.is_active and self.magic_meter.get_energy_level() < 0.3:
            result = apply_magic_aura(result, mask, color=(255, 0, 0))
        
        return result
    
    def render_ui(self, frame: np.ndarray) -> np.ndarray:
        """
        Render UI overlays
        
        Args:
            frame: Processed frame
        
        Returns:
            Frame with UI
        """
        # Draw magic meter
        self.magic_meter.draw(frame)
        
        # Draw main UI
        active_spell = None
        if self.spell_book.active_spell:
            active_spell = self.spell_book.active_spell
        
        frame = self.ui.draw_frame(
            frame,
            mode=self.current_mode,
            energy_level=self.magic_meter.get_energy_level(),
            show_help=self.show_help,
            active_spell=active_spell,
            dt=self.dt
        )
        
        # Draw gesture debug if enabled
        if self.show_gesture_debug:
            frame = self.gesture_recognizer.draw_landmarks(frame)
        
        return frame
    
    def run(self):
        """Main application loop"""
        print("\n🪄 Starting Invisible Cloak Application...")
        
        # Capture background
        self.capture_background()
        
        if self.background is None:
            print("❌ Failed to capture background!")
            return
        
        print("\n✨ Application running!")
        print("Press 'H' to toggle help")
        print("Press 'Q' to quit\n")
        
        self.running = True
        
        while self.running:
            # Calculate delta time
            current_time = time.time()
            self.dt = current_time - self.last_time
            self.last_time = current_time
            
            # Read frame
            ret, frame = self.cap.read()
            if not ret:
                print("❌ Failed to read frame!")
                break
            
            # Mirror frame for more intuitive interaction
            frame = cv2.flip(frame, 1)
            
            # Process frame
            processed_frame = self.process_frame(frame)
            
            # Render UI
            final_frame = self.render_ui(processed_frame)
            
            # Display
            cv2.imshow("Invisible Cloak", final_frame)
            
            # Process input
            key = cv2.waitKey(1) & 0xFF
            self.process_input(key)
            
            # Update spell book
            self.spell_book.update(self.dt)
            
            # Update frame count
            self.frame_count += 1
        
        # Cleanup
        self.cleanup()
    
    def cleanup(self):
        """Cleanup resources"""
        print("\n🧹 Cleaning up...")
        self.cap.release()
        cv2.destroyAllWindows()
        print("✅ Goodbye!")


def main():
    """Main entry point"""
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║           🪄  THE INVISIBLE CLOAK  🪄                 ║
    ║                                                       ║
    ║     "Inspired by Harry Potter's Invisibility Cloak"  ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    try:
        app = InvisibleCloakApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n⚡ Interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
