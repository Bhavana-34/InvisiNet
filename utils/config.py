"""
Configuration settings for the Invisible Cloak project
"""

# Camera settings
CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAMERA_FPS = 30

# Segmentation settings
SEGMENTATION_MODEL = "unet"
CONFIDENCE_THRESHOLD = 0.7
TEMPORAL_SMOOTHING = 0.8

# Magic effects settings
MAGIC_EFFECTS = {
    'ripple': {
        'enabled': True,
        'duration': 1.5,  # seconds
        'intensity': 0.8
    },
    'sparkle': {
        'enabled': True,
        'particle_count': 100,
        'lifetime': 1.0
    },
    'dissolve': {
        'enabled': True,
        'duration': 2.0,
        'style': 'pixel_magic'
    },
    'trail': {
        'enabled': True,
        'length': 15,
        'fade_rate': 0.9
    }
}

# Spell settings
SPELLS = {
    'DISILLUSIONMENT': {
        'gesture': 'open_palm',
        'key': 'd',
        'effect': 'activate_cloak',
        'voice': 'disillusionment'
    },
    'FINITE': {
        'gesture': 'closed_fist',
        'key': 'f',
        'effect': 'deactivate_cloak',
        'voice': 'finite'
    },
    'REVELIO': {
        'gesture': 'index_point',
        'key': 'r',
        'effect': 'partial_reveal',
        'voice': 'revelio'
    }
}

# Magic meter settings
MAGIC_METER = {
    'max_energy': 100,
    'depletion_rate_moving': 0.5,  # per frame
    'depletion_rate_still': 0.0,
    'regeneration_rate': 0.3,  # per frame
    'movement_threshold': 5.0,  # pixels
}

# Invisibility modes
INVISIBILITY_MODES = {
    'FULL': 'full_invisibility',
    'PARTIAL': 'partial_invisibility',
    'MARAUDER': 'marauders_map',
    'OFF': 'disabled'
}

# Partial invisibility settings
PARTIAL_INVISIBILITY = {
    'torso_alpha': 0.1,  # Almost invisible
    'arms_alpha': 0.7,   # Semi-visible
    'hands_alpha': 1.0,  # Fully visible
    'head_alpha': 0.5,   # Semi-transparent
    'legs_alpha': 0.3    # Mostly invisible
}

# Marauder's Map settings
MARAUDER_MAP = {
    'outline_color': (255, 215, 0),  # Gold
    'outline_thickness': 3,
    'glow_intensity': 30,
    'glow_color': (255, 223, 0),  # Light gold
    'footprint_trail': True,
    'footprint_lifetime': 2.0
}

# Environment interaction settings
ENVIRONMENT = {
    'lighting_response': True,
    'dark_room_color': (100, 150, 255),  # Blue shimmer
    'bright_light_fade': 0.8,
    'motion_ripple': True,
    'optical_flow_threshold': 2.0
}

# UI settings
UI = {
    'theme': 'hogwarts',
    'font': 'Arial',
    'font_size': 20,
    'colors': {
        'primary': (139, 69, 19),     # Saddle brown
        'secondary': (255, 215, 0),    # Gold
        'background': (20, 20, 30),    # Dark blue-gray
        'text': (255, 255, 255),       # White
        'magic': (138, 43, 226)        # Purple
    },
    'show_fps': True,
    'show_magic_meter': True,
    'show_spell_name': True,
    'spell_display_duration': 2.0  # seconds
}

# Performance settings
PERFORMANCE = {
    'use_gpu': True,
    'optimize_inference': True,
    'max_frame_skip': 2,
    'target_fps': 30
}

# Background capture settings
BACKGROUND_CAPTURE = {
    'num_frames': 60,  # Number of frames to capture for background
    'delay_message': "Stand aside! Capturing background...",
    'countdown': 3
}
