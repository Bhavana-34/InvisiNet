"""
Spell system for managing spell casting
"""
from enum import Enum
from typing import Callable, Optional
import time


class SpellType(Enum):
    """Types of spells"""
    DISILLUSIONMENT = "disillusionment"
    FINITE = "finite"
    REVELIO = "revelio"
    LUMOS = "lumos"  # Extra spell for effects


class SpellState(Enum):
    """Spell casting states"""
    IDLE = "idle"
    CASTING = "casting"
    ACTIVE = "active"
    FADING = "fading"


class Spell:
    """Represents a single spell"""
    
    def __init__(self, spell_type: SpellType, duration: float = 0.0,
                 cooldown: float = 1.0):
        """
        Initialize spell
        
        Args:
            spell_type: Type of spell
            duration: Duration of spell effect (0 = permanent until deactivated)
            cooldown: Cooldown time before spell can be cast again
        """
        self.type = spell_type
        self.duration = duration
        self.cooldown = cooldown
        
        self.state = SpellState.IDLE
        self.cast_time = 0.0
        self.last_cast_time = 0.0
    
    def cast(self) -> bool:
        """
        Attempt to cast the spell
        
        Returns:
            True if spell was successfully cast
        """
        current_time = time.time()
        
        # Check cooldown
        if current_time - self.last_cast_time < self.cooldown:
            return False
        
        self.state = SpellState.CASTING
        self.cast_time = current_time
        self.last_cast_time = current_time
        
        return True
    
    def update(self, dt: float):
        """
        Update spell state
        
        Args:
            dt: Delta time
        """
        current_time = time.time()
        
        if self.state == SpellState.CASTING:
            # Transition to active after short delay
            if current_time - self.cast_time > 0.5:
                self.state = SpellState.ACTIVE
        
        elif self.state == SpellState.ACTIVE:
            # Check if spell duration expired
            if self.duration > 0 and current_time - self.cast_time > self.duration:
                self.state = SpellState.FADING
        
        elif self.state == SpellState.FADING:
            # Return to idle
            self.state = SpellState.IDLE
    
    def deactivate(self):
        """Deactivate the spell"""
        if self.state == SpellState.ACTIVE:
            self.state = SpellState.FADING
    
    def is_on_cooldown(self) -> bool:
        """Check if spell is on cooldown"""
        current_time = time.time()
        return current_time - self.last_cast_time < self.cooldown


class SpellBook:
    """Manages all available spells"""
    
    def __init__(self):
        """Initialize spell book"""
        self.spells = {
            SpellType.DISILLUSIONMENT: Spell(SpellType.DISILLUSIONMENT, 
                                             duration=0, cooldown=1.0),
            SpellType.FINITE: Spell(SpellType.FINITE, 
                                   duration=0, cooldown=0.5),
            SpellType.REVELIO: Spell(SpellType.REVELIO, 
                                    duration=5.0, cooldown=2.0),
            SpellType.LUMOS: Spell(SpellType.LUMOS, 
                                  duration=3.0, cooldown=1.0),
        }
        
        self.active_spell: Optional[SpellType] = None
        
        # Spell callbacks
        self.on_spell_cast: Optional[Callable] = None
        self.on_spell_activate: Optional[Callable] = None
        self.on_spell_deactivate: Optional[Callable] = None
    
    def cast_spell(self, spell_type: SpellType) -> bool:
        """
        Cast a spell
        
        Args:
            spell_type: Type of spell to cast
        
        Returns:
            True if spell was successfully cast
        """
        if spell_type not in self.spells:
            return False
        
        spell = self.spells[spell_type]
        
        if spell.cast():
            # Deactivate previous spell if any
            if self.active_spell and self.active_spell != spell_type:
                self.deactivate_spell(self.active_spell)
            
            self.active_spell = spell_type
            
            # Trigger callback
            if self.on_spell_cast:
                self.on_spell_cast(spell_type)
            
            return True
        
        return False
    
    def deactivate_spell(self, spell_type: SpellType):
        """
        Deactivate a spell
        
        Args:
            spell_type: Type of spell to deactivate
        """
        if spell_type in self.spells:
            spell = self.spells[spell_type]
            spell.deactivate()
            
            if self.active_spell == spell_type:
                self.active_spell = None
            
            # Trigger callback
            if self.on_spell_deactivate:
                self.on_spell_deactivate(spell_type)
    
    def update(self, dt: float):
        """
        Update all spells
        
        Args:
            dt: Delta time
        """
        for spell in self.spells.values():
            spell.update(dt)
    
    def get_spell_state(self, spell_type: SpellType) -> SpellState:
        """
        Get state of a spell
        
        Args:
            spell_type: Type of spell
        
        Returns:
            Spell state
        """
        if spell_type in self.spells:
            return self.spells[spell_type].state
        return SpellState.IDLE
    
    def is_spell_active(self, spell_type: SpellType) -> bool:
        """
        Check if spell is active
        
        Args:
            spell_type: Type of spell
        
        Returns:
            True if spell is active
        """
        return self.get_spell_state(spell_type) == SpellState.ACTIVE


class SpellBindings:
    """Maps inputs to spells"""
    
    def __init__(self):
        """Initialize spell bindings"""
        # Keyboard bindings
        self.key_bindings = {
            ord('d'): SpellType.DISILLUSIONMENT,
            ord('D'): SpellType.DISILLUSIONMENT,
            ord('f'): SpellType.FINITE,
            ord('F'): SpellType.FINITE,
            ord('r'): SpellType.REVELIO,
            ord('R'): SpellType.REVELIO,
            ord('l'): SpellType.LUMOS,
            ord('L'): SpellType.LUMOS,
        }
        
        # Gesture bindings (imported from controls.gesture)
        self.gesture_bindings = {
            'open_palm': SpellType.DISILLUSIONMENT,
            'closed_fist': SpellType.FINITE,
            'index_point': SpellType.REVELIO,
            'peace_sign': SpellType.LUMOS,
        }
    
    def get_spell_from_key(self, key: int) -> Optional[SpellType]:
        """
        Get spell type from keyboard key
        
        Args:
            key: Key code
        
        Returns:
            Spell type or None
        """
        return self.key_bindings.get(key)
    
    def get_spell_from_gesture(self, gesture_name: str) -> Optional[SpellType]:
        """
        Get spell type from gesture name
        
        Args:
            gesture_name: Name of gesture
        
        Returns:
            Spell type or None
        """
        return self.gesture_bindings.get(gesture_name)


def get_spell_incantation(spell_type: SpellType) -> str:
    """
    Get the incantation text for a spell
    
    Args:
        spell_type: Type of spell
    
    Returns:
        Incantation text
    """
    incantations = {
        SpellType.DISILLUSIONMENT: "Disillusionment!",
        SpellType.FINITE: "Finite Incantatem!",
        SpellType.REVELIO: "Revelio!",
        SpellType.LUMOS: "Lumos!",
    }
    return incantations.get(spell_type, "")


def get_spell_description(spell_type: SpellType) -> str:
    """
    Get the description of a spell
    
    Args:
        spell_type: Type of spell
    
    Returns:
        Spell description
    """
    descriptions = {
        SpellType.DISILLUSIONMENT: "Makes the target invisible",
        SpellType.FINITE: "Ends magical effects",
        SpellType.REVELIO: "Reveals hidden objects and people",
        SpellType.LUMOS: "Creates light (adds glow effect)",
    }
    return descriptions.get(spell_type, "")
