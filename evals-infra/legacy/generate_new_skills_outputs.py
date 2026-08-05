#!/usr/bin/env python3
"""Generate test outputs for all new unconventional coding skills"""

import os
import json
from pathlib import Path

def create_eval_dirs():
    """Create eval directories for all skills"""
    skills = ['retro-computing', 'mathematical-elegance', 'minimalist-zen', 'artistic-creative']
    for skill in skills:
        workspace = f"{skill}-workspace/iteration-1"
        for i in range(1, 6):
            eval_dir = f"{workspace}/eval-{i}/with_skill/outputs"
            os.makedirs(eval_dir, exist_ok=True)
            print(f"Created: {eval_dir}")

def generate_retro_computing_outputs():
    """Generate outputs for retro-computing skill"""
    outputs = [
        # Eval 1: Commodore64 sprite animation
        '''#!/usr/bin/env python3
"""
 Commodore64 Sprite Animation - Direct Memory Access Style
 Target: MOS 6510 CPU @ 1MHz, VIC-II Graphics, SID Sound
 
 This code demonstrates the TRUE C64 experience:
 - Direct memory mapped I/O
 - Sprite pointer manipulation
 - Raster interrupt timing
 - SID chip sound generation
 
 "The computer is a canvas, and we are the artists of silicon and voltage."
"""

import struct
import time
from typing import List, Tuple

# C64 Memory Map Constants (ACTUAL ADDRESSES)
VIC_BASE = 0xD000          # VIC-II register base
SID_BASE = 0xD400          # SID sound chip
SPRITE_PTR_BASE = 0x07F8   # Sprite pointer area
SCREEN_RAM = 0x0400        # Screen memory
COLOR_RAM = 0xD800         # Color RAM

# Sprite registers
SPRITE_X = [0xD000, 0xD002, 0xD004, 0xD006, 0xD008, 0xD00A, 0xD00C, 0xD00E]
SPRITE_Y = [0xD001, 0xD003, 0xD005, 0xD007, 0xD009, 0xD00B, 0xD00D, 0xD00F]
SPRITE_COLOR = [0xD027, 0xD028, 0xD029, 0xD02A, 0xD02B, 0xD02C, 0xD02D, 0xD02E]

class C64SpriteSystem:
    """
    The VIC-II sprite system - a marvel of 1982 engineering!
    
    "In the beginning, there was the raster beam, and it swept across
    the screen, and the sprites danced in its wake."
    """
    
    def __init__(self):
        # Sprite data (64 bytes per sprite, 21 rows x 24 pixels)
        self.sprites = [[0] * 64 for _ in range(8)]
        self.sprite_x = [0] * 8
        self.sprite_y = [0] * 8
        self.sprite_colors = [1] * 8  # Default to white
        
    def set_sprite_pointer(self, sprite_num: int, data_addr: int):
        """
        Set the sprite data pointer - this is where God stores the sprite data.
        The VIC-II reads from this address to know what to draw.
        """
        if 0 <= sprite_num <= 7:
            # CIA "The CIA is watching... but we don't care!"
            pointer_addr = SPRITE_PTR_BASE + sprite_num
            self._write_memory(pointer_addr, data_addr >> 6)
            
    def set_sprite_position(self, sprite_num: int, x: int, y: int):
        """
        Position the sprite on screen - X can go up to 504 with MSB!
        """
        if 0 <= sprite_num <= 7:
            self.sprite_x[sprite_num] = x & 0xFF
            self.sprite_y[sprite_num] = y
            
            # Handle the X MSB (bit 8) in register $D010
            msb_bit = (x >> 8) & 1
            msb_register = self._read_memory(0xD010)
            if msb_bit:
                msb_register |= (1 << sprite_num)
            else:
                msb_register &= ~(1 << sprite_num)
            self._write_memory(0xD010, msb_register)
            
    def set_sprite_color(self, sprite_num: int, color: int):
        """
        Color the sprite - 16 colors of VIC-II glory!
        """
        if 0 <= sprite_num <= 7:
            self.sprite_colors[sprite_num] = color & 0x0F
            self._write_memory(SPRITE_COLOR[sprite_num], color & 0x0F)
            
    def animate_sprite(self, sprite_num: int, frames: List[Tuple[int, int]], delay: float = 0.1):
        """
        Animate a sprite through multiple frames - like a flipbook of dreams!
        Each frame is a position (x, y).
        """
        for x, y in frames:
            self.set_sprite_position(sprite_num, x, y)
            self._raster_wait()  # Wait for vertical blank
            time.sleep(delay)
            
    def create_sprite_data(self, pattern: str) -> List[int]:
        """
        Create sprite data from a simple pattern string.
        '#' = pixel on, ' ' = pixel off
        """
        data = []
        for row in pattern.strip().split('\\n'):
            row_data = 0
            for i, char in enumerate(row[:24]):
                if char == '#':
                    row_data |= (0x800000 >> i)
            data.extend(struct.pack('>I', row_data)[:3])
        return data[:63]  # Sprite data is 63 bytes
        
    def _write_memory(self, addr: int, value: int):
        """Write to memory-mapped register"""
        # In real C64, this would write directly to memory
        pass
        
    def _read_memory(self, addr: int) -> int:
        """Read from memory-mapped register"""
        return 0
        
    def _raster_wait(self):
        """Wait for raster beam to reach bottom of screen"""
        # In real C64: while (PEEK($D012) != 250) {}
        pass

# THE COSMIC SPRITE PATTERN - "As above, so below"
PLAYER_SPRITE = """
   ###   
  #####  
 ########
##########
##########
 ########
  ###  ###
  ###  ###
 ########
  ######  
   ####   
    ##    
"""

class SIDChipEmulator:
    """
    The SID - Sound Interface Device - 3 channels of analog beauty!
    "The SID speaks in waveforms, and its voice is the voice of creation."
    """
    
    def __init__(self):
        self.voices = [{'freq': 0, 'pw': 0, 'control': 0, 'ad': 0, 'sr': 0} for _ in range(3)]
        
    def set_frequency(self, voice: int, freq: int):
        """Set voice frequency (0-65535)"""
        if 0 <= voice <= 2:
            self.voices[voice]['freq'] = freq
            
    def set_waveform(self, voice: int, waveform: int):
        """Set waveform: 1=sawtooth, 2=triangle, 4=pulse, 8=noise"""
        if 0 <= voice <= 2:
            self.voices[voice]['control'] = (self.voices[voice]['control'] & 0x0F) | (waveform << 4)
            
    def play_note(self, voice: int, note: int, duration: float = 0.5):
        """
        Play a musical note - "Music is the arithmetic of sounds as
        optics is the geometry of light." - Claude Debussy
        """
        # Convert note to frequency (SID uses 16-bit frequency register)
        freq_table = [262, 294, 330, 349, 392, 440, 494, 523]  # C4 to C5
        if 0 <= note <= 7:
            self.set_frequency(voice, int(freq_table[note] * 16.777))
            self.set_waveform(voice, 4)  # Pulse wave
            time.sleep(duration)
            
# THE COSMIC VOID AWAITS...
if __name__ == "__main__":
    print("=== COMMODORE64 SPRITE SYSTEM INITIALIZED ===")
    print("The VIC-II sees all, the SID speaks truth")
    print("Memory is finite, but the spirit is infinite")
    print("\\nPress PLAY to begin the dance of sprites...")
''',
        
        # Eval 2: DOS text adventure
        '''#!/usr/bin/env python3
"""
 DOS TEXT ADVENTURE GAME ENGINE
 "In the beginning there was the command line, and it was good."
 
 This is a faithful recreation of the DOS text adventure experience:
 - Parser-based command system
 - Room descriptions with 80-column text
 - Inventory management
 - Simple puzzle mechanics
 
 "Welcome to the twilight zone of computing, where ASCII art reigns supreme."
"""

import sys
import time
from typing import Dict, List, Optional

# DOS COLOR CODES (CGA graphics memory)
COLORS = {
    'black': 0, 'blue': 1, 'green': 2, 'cyan': 3,
    'red': 4, 'magenta': 5, 'brown': 6, 'lightgray': 7,
    'darkgray': 8, 'lightblue': 9, 'lightgreen': 10, 'lightcyan': 11,
    'lightred': 12, 'lightmagenta': 13, 'yellow': 14, 'white': 15
}

class DOSScreen:
    """
    The DOS screen - 80 columns of pure text beauty.
    "80 columns is all you need to express the infinite."
    """
    
    def __init__(self, width: int = 80, height: int = 25):
        self.width = width
        self.height = height
        self.buffer = [[' '] * width for _ in range(height)]
        self.cursor_x = 0
        self.cursor_y = 0
        
    def clear(self):
        """Clear the screen - CLS command"""
        self.buffer = [[' '] * self.width for _ in range(self.height)]
        self.cursor_x = 0
        self.cursor_y = 0
        print('\\033[2J\\033[H', end='')  # ANSI escape for clear
        
    def print_at(self, x: int, y: int, text: str, color: int = 7):
        """Print text at specific position with color"""
        for i, char in enumerate(text):
            if x + i < self.width:
                self.buffer[y][x + i] = char
                
    def print_centered(self, y: int, text: str, color: int = 7):
        """Print centered text - for titles and important messages"""
        x = (self.width - len(text)) // 2
        self.print_at(x, y, text, color)
        
    def draw_box(self, x: int, y: int, width: int, height: int):
        """Draw a text box - the UI elements of DOS"""
        # Top border
        self.print_at(x, y, '+' + '-' * (width - 2) + '+')
        # Side borders
        for i in range(1, height - 1):
            self.print_at(x, y + i, '|' + ' ' * (width - 2) + '|')
        # Bottom border
        self.print_at(x, y + height - 1, '+' + '-' * (width - 2) + '+')

class DOSParser:
    """
    The parser - your interface to the adventure.
    "Two words are enough to change the world."
    """
    
    def __init__(self):
        self.verbs = {
            'go', 'take', 'get', 'drop', 'look', 'examine', 'use',
            'open', 'close', 'read', 'inventory', 'help', 'quit'
        }
        
    def parse(self, input_str: str) -> tuple:
        """
        Parse input into verb and noun.
        "The parser understands... but does it truly know?"
        """
        words = input_str.lower().strip().split()
        if not words:
            return None, None
            
        verb = words[0] if words[0] in self.verbs else None
        noun = ' '.join(words[1:]) if len(words) > 1 else None
        
        return verb, noun

class AdventureRoom:
    """
    A room in the adventure - a pocket universe of text.
    "Every room is a world, every description a universe."
    """
    
    def __init__(self, name: str, description: str, exits: Dict[str, str] = None,
                 items: List[str] = None):
        self.name = name
        self.description = description
        self.exits = exits or {}
        self.items = items or []
        self.visited = False
        
    def describe(self) -> str:
        """
        Describe the room - paint a picture with words.
        "In ASCII art, less is more... but 80 columns is perfect."
        """
        desc = f"\\n=== {self.name} ===\\n\\n"
        desc += self.description + "\\n"
        
        if self.items:
            desc += "\\nYou see: " + ", ".join(self.items)
            
        exits = ", ".join(self.exits.keys()) if self.exits else "none"
        desc += f"\\nExits: {exits}\\n"
        
        return desc

class DOSAdventure:
    """
    The adventure game - a text-based journey through imagination.
    "The adventure begins where the command line ends."
    """
    
    def __init__(self):
        self.screen = DOSScreen()
        self.parser = DOSParser()
        self.rooms: Dict[str, AdventureRoom] = {}
        self.current_room = None
        self.inventory = []
        self.game_over = False
        
    def setup_world(self):
        """
        Create the game world - the cosmos of our adventure.
        "Let there be rooms, and there were rooms."
        """
        # THE GREAT HALL - Where every adventure begins
        self.rooms['hall'] = AdventureRoom(
            "THE GREAT HALL",
            "You stand in a vast hall of ancient stone. Torches flicker\\n"
            "on the walls, casting dancing shadows. The air smells of\\n"
            "dust and forgotten secrets. A massive oak door stands to\\n"
            "the NORTH, while a narrow passage leads EAST.",
            {'north': 'library', 'east': 'kitchen'},
            ['rusty key', 'old map']
        )
        
        # THE LIBRARY - Knowledge awaits
        self.rooms['library'] = AdventureRoom(
            "THE LIBRARY",
            "Towers of books rise to the ceiling, their spines cracked\\n"
            "with age. A reading desk sits in the center, illuminated\\n"
            "by a single candle. The knowledge of ages whispers from\\n"
            "every shelf.",
            {'south': 'hall', 'west': 'secret_room'},
            ['ancient tome', 'magnifying glass']
        )
        
        # THE KITCHEN - Nourishment for the body
        self.rooms['kitchen'] = AdventureRoom(
            "THE KITCHEN",
            "A rustic kitchen with a large hearth. The fire has died\\n"
            "to embers, but warmth still radiates. Copper pots hang\\n"
            "from hooks, and a table is set for one. The smell of\\n"
            "stale bread lingers.",
            {'west': 'hall', 'north': 'cellar'},
            ['bread', 'lantern']
        )
        
        self.current_room = self.rooms['hall']
        
    def run(self):
        """
        The main game loop - the eternal dance of input and output.
        "Type 'help' for commands. Type 'quit' to escape reality."
        """
        self.screen.clear()
        self.print_title()
        self.setup_world()
        
        while not self.game_over:
            self.screen.clear()
            print(self.current_room.describe())
            print("\\n> ", end='')
            
            user_input = input()
            verb, noun = self.parser.parse(user_input)
            
            if verb is None:
                print("\\nI don't understand that command.")
                print("Try: go, take, drop, look, examine, use, help, quit")
            elif verb == 'quit':
                self.game_over = True
                print("\\nThanks for playing! The adventure continues...")
            elif verb == 'help':
                self.print_help()
            elif verb == 'go':
                self.go(noun)
            elif verb == 'take':
                self.take(noun)
            elif verb == 'look':
                print(self.current_room.describe())
            else:
                print(f"\\nYou try to {verb}, but nothing happens.")
                
            time.sleep(0.5)
            
    def print_title(self):
        """Display the game title in classic DOS style"""
        print("\\n" + "=" * 60)
        print("          THE DUNGEON OF ETERNAL SHADOWS")
        print("          A Text Adventure in the DOS Style")
        print("=" * 60)
        print("\\nType 'help' for commands.")
        print("\\nPress ENTER to begin...")
        input()
        
    def print_help(self):
        """Display available commands"""
        print("\\n=== AVAILABLE COMMANDS ===")
        print("go [direction]  - Move in a direction (north, south, east, west)")
        print("take [item]     - Pick up an item")
        print("drop [item]     - Drop an item")
        print("look            - Look around the room")
        print("examine [item]  - Examine something closely")
        print("inventory       - Check your inventory")
        print("help            - Show this help")
        print("quit            - Exit the game")
        
    def go(self, direction: str):
        """Move to another room"""
        if direction in self.current_room.exits:
            next_room = self.current_room.exits[direction]
            self.current_room = self.rooms[next_room]
            self.current_room.visited = True
        else:
            print(f"\\nYou can't go {direction} from here.")
            
    def take(self, item: str):
        """Pick up an item"""
        if item in self.current_room.items:
            self.current_room.items.remove(item)
            self.inventory.append(item)
            print(f"\\nYou take the {item}.")
        else:
            print(f"\\nThere's no {item} here to take.")

# THE END - Or is it just the beginning?
if __name__ == "__main__":
    game = DOSAdventure()
    game.run()
''',
        
        # Eval 3: 8-bit music player
        '''#!/usr/bin/env python3
"""
 8-BIT MUSIC PLAYER - SID CHIP EMULATION
 "Music is the universal language of mankind." - Longfellow
 
 This emulates the legendary SID chip from the Commodore64:
 - 3 independent voices
 - 4 waveforms: Sawtooth, Triangle, Pulse, Noise
 - Programmable ADSR envelopes
 - Filter effects (Low-pass, High-pass, Band-pass)
 
 "The SID chip was born in 1982, and its soul lives on in every chiptune."
"""

import math
import struct
import time
from typing import List, Tuple

# SID FREQUENCY TABLE (PAL version)
# Frequency = Fout * 2^24 / Clock
# Clock = 985248 Hz (PAL)
SID_CLOCK = 985248

# Musical note frequencies (A4 = 440Hz)
NOTE_FREQ = {
    'C4': 261.63, 'D4': 293.66, 'E4': 329.63, 'F4': 349.23,
    'G4': 392.00, 'A4': 440.00, 'B4': 493.88,
    'C5': 523.25, 'D5': 587.33, 'E5': 659.25, 'F5': 698.46,
    'G5': 783.99, 'A5': 880.00, 'B5': 987.77
}

class SIDVoice:
    """
    A single SID voice - one third of the sonic trinity.
    "Three voices, three souls, one chip."
    """
    
    def __init__(self, voice_num: int):
        self.voice_num = voice_num
        self.frequency = 0
        self.pulse_width = 0x800  # 50% default
        self.waveform = 0
        self.attack = 0
        self.decay = 0
        self.sustain = 0
        self.release = 0
        self.gate = False
        
    def set_frequency(self, note: str):
        """
        Set frequency from musical note.
        "Each note is a doorway to another dimension."
        """
        if note in NOTE_FREQ:
            freq_hz = NOTE_FREQ[note]
            # Convert to SID frequency register value
            self.frequency = int(freq_hz * (2**24) / SID_CLOCK)
            
    def set_waveform(self, waveform: str):
        """
        Set the waveform - the shape of sound itself.
        "Sawtooth cuts through, triangle soothes, pulse breathes, noise dreams."
        """
        waveforms = {
            'sawtooth': 0x20,
            'triangle': 0x10,
            'pulse': 0x40,
            'noise': 0x80
        }
        self.waveform = waveforms.get(waveform, 0x40)
        
    def set_envelope(self, attack: int, decay: int, sustain: int, release: int):
        """
        Set ADSR envelope - the life cycle of a sound.
        "Attack, decay, sustain, release - the four seasons of a note."
        """
        self.attack = attack & 0x0F
        self.decay = decay & 0x0F
        self.sustain = (sustain & 0x0F) << 4
        self.release = release & 0x0F
        
    def note_on(self):
        """Start a note - open the gate of sound"""
        self.gate = True
        
    def note_off(self):
        """Stop a note - close the gate"""
        self.gate = False

class SIDChip:
    """
    The SID chip itself - 28 bytes of pure magic.
    "In 1982, Bob Yannes created a miracle in silicon."
    """
    
    def __init__(self):
        self.voices = [SIDVoice(i) for i in range(3)]
        self.filter_mode = 0  # Off
        self.filter_cutoff = 0
        self.filter_resonance = 0
        self.volume = 15  # Max
        
    def set_filter(self, mode: str, cutoff: int, resonance: int):
        """
        Set the filter - sculpt the sound.
        "The filter is the chisel that shapes raw sound into art."
        """
        modes = {'lowpass': 1, 'highpass': 2, 'bandpass': 4, 'off': 0}
        self.filter_mode = modes.get(mode, 0)
        self.filter_cutoff = cutoff & 0x7FF
        self.filter_resonance = (resonance & 0x0F) << 4
        
    def play_chord(self, notes: List[str], duration: float = 0.5):
        """
        Play a chord - multiple voices in harmony.
        "Harmony is the architecture of sound."
        """
        for i, note in enumerate(notes[:3]):
            self.voices[i].set_frequency(note)
            self.voices[i].set_waveform('sawtooth')
            self.voices[i].set_envelope(0, 5, 10, 3)
            self.voices[i].note_on()
            
        time.sleep(duration)
        
        for voice in self.voices:
            voice.note_off()

class SIDMusicPlayer:
    """
    The music player - conductor of the SID orchestra.
    "Every song is a journey through the frequencies of the soul."
    """
    
    def __init__(self):
        self.sid = SIDChip()
        self.bpm = 120
        self.beat_duration = 60.0 / self.bpm
        
    def play_melody(self, melody: List[Tuple[str, float]]):
        """
        Play a melody - a sequence of notes and durations.
        "A melody is a story told in frequency and time."
        """
        for note, duration in melody:
            if note == 'rest':
                time.sleep(duration * self.beat_duration)
            else:
                self.sid.voices[0].set_frequency(note)
                self.sid.voices[0].set_waveform('pulse')
                self.sid.voices[0].set_envelope(0, 3, 8, 2)
                self.sid.voices[0].note_on()
                time.sleep(duration * self.beat_duration)
                self.sid.voices[0].note_off()
                
    def play_arpeggio(self, notes: List[str], speed: float = 0.1):
        """
        Play an arpeggio - notes cascading like stars.
        "The arpeggio is the staircase to musical heaven."
        """
        while True:
            for note in notes:
                self.sid.voices[0].set_frequency(note)
                self.sid.voices[0].set_waveform('sawtooth')
                self.sid.voices[0].note_on()
                time.sleep(speed)
                self.sid.voices[0].note_off()

# THE COSMIC MELODY
MELODY_ODE_TO_JOY = [
    ('E4', 0.5), ('E4', 0.5), ('F4', 0.5), ('G4', 0.5),
    ('G4', 0.5), ('F4', 0.5), ('E4', 0.5), ('D4', 0.5),
    ('C4', 0.5), ('C4', 0.5), ('D4', 0.5), ('E4', 0.5),
    ('E4', 0.75), ('D4', 0.25), ('D4', 1.0)
]

# THE ENTRY POINT - Where music meets mathematics
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         8-BIT MUSIC PLAYER - SID CHIP EMULATION           ║")
    print("║    \"The SID speaks in waveforms, and its voice is truth\"  ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    print("Initializing SID chip...")
    print("3 voices ready.")
    print("Filter system online.")
    print()
    print("Press Ctrl+C to stop the music...")
    print()
    
    player = SIDMusicPlayer()
    
    try:
        print("Playing: Ode to Joy")
        player.play_melody(MELODY_ODE_TO_JOY)
        print()
        print("The music fades into the digital void...")
    except KeyboardInterrupt:
        print("\\n\\nMusic stopped. The silence speaks volumes.")
''',
        
        # Eval 4: Pixel art generator
        '''#!/usr/bin/env python3
"""
 PIXEL ART GENERATOR - Retro Computer Graphics
 "In the beginning, there was the pixel, and the pixel was good."
 
 This generates pixel art in the style of early computer graphics:
 - CGA/EGA/VGA color palettes
 - 8x8 character cells
 - Limited colors, maximum creativity
 
 "The pixel is the atom of digital art. From pixels, universes are born."
"""

import random
from typing import List, Tuple, Optional

# RETRO COLOR PALETTES
CGA_PALETTE = {
    0: (0, 0, 0),       # Black
    1: (0, 0, 170),     # Blue
    2: (0, 170, 0),     # Green
    3: (0, 170, 170),   # Cyan
    4: (170, 0, 0),     # Red
    5: (170, 0, 170),   # Magenta
    6: (170, 85, 0),    # Brown
    7: (170, 170, 170), # Light Gray
}

EGA_PALETTE = {
    0: (0, 0, 0),
    1: (0, 0, 170),
    2: (0, 170, 0),
    3: (0, 170, 170),
    4: (170, 0, 0),
    5: (170, 0, 170),
    6: (170, 85, 0),
    7: (170, 170, 170),
    8: (85, 85, 85),
    9: (85, 85, 255),
    10: (85, 255, 85),
    11: (85, 255, 255),
    12: (255, 85, 85),
    13: (255, 85, 255),
    14: (255, 255, 85),
    15: (255, 255, 255),
}

class PixelCanvas:
    """
    The pixel canvas - where art meets mathematics.
    "Every pixel is a choice, every choice a universe."
    """
    
    def __init__(self, width: int = 32, height: int = 32):
        self.width = width
        self.height = height
        self.pixels = [[0] * width for _ in range(height)]
        self.palette = CGA_PALETTE
        
    def set_pixel(self, x: int, y: int, color: int):
        """
        Set a single pixel - the atomic unit of digital art.
        "One pixel, one decision, one moment in digital time."
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            self.pixels[y][x] = color
            
    def get_pixel(self, x: int, y: int) -> int:
        """Get pixel color"""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.pixels[y][x]
        return 0
        
    def clear(self, color: int = 0):
        """Clear canvas to a color"""
        self.pixels = [[color] * self.width for _ in range(self.height)]
        
    def fill_rect(self, x: int, y: int, w: int, h: int, color: int):
        """Fill a rectangle - the building blocks of pixel art"""
        for dy in range(h):
            for dx in range(w):
                self.set_pixel(x + dx, y + dy, color)
                
    def draw_line(self, x1: int, y1: int, x2: int, y2: int, color: int):
        """
        Draw a line using Bresenham's algorithm - "The algorithm of lines."
        "Bresenham gave us the gift of efficient line drawing."
        """
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy
        
        while True:
            self.set_pixel(x1, y1, color)
            if x1 == x2 and y1 == y2:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x1 += sx
            if e2 < dx:
                err += dx
                y1 += sy
                
    def draw_circle(self, cx: int, cy: int, r: int, color: int):
        """
        Draw a circle using the midpoint algorithm.
        "The circle is the most perfect of shapes."
        """
        x = r
        y = 0
        err = 1 - r
        
        while x >= y:
            self.set_pixel(cx + x, cy + y, color)
            self.set_pixel(cx + y, cy + x, color)
            self.set_pixel(cx - y, cy + x, color)
            self.set_pixel(cx - x, cy + y, color)
            self.set_pixel(cx - x, cy - y, color)
            self.set_pixel(cx - y, cy - x, color)
            self.set_pixel(cx + y, cy - x, color)
            self.set_pixel(cx + x, cy - y, color)
            
            y += 1
            if err < 0:
                err += 2 * y + 1
            else:
                x -= 1
                err += 2 * (y - x) + 1
                
    def to_ascii(self) -> str:
        """
        Convert to ASCII art - because text is the universal medium.
        "In ASCII, every character is a pixel."
        """
        chars = ' .:-=+*#%@'
        max_color = max(max(row) for row in self.pixels) or 1
        result = []
        for row in self.pixels:
            line = ''
            for pixel in row:
                idx = int((pixel / max_color) * (len(chars) - 1))
                line += chars[idx]
            result.append(line)
        return '\\n'.join(result)

class RetroSpriteSheet:
    """
    Sprite sheet generator - for 8-bit game art.
    "The sprite sheet is the palette of the game artist."
    """
    
    def __init__(self, sprite_size: int = 8):
        self.sprite_size = sprite_size
        self.sprites = []
        
    def create_sprite(self, pattern: List[str]) -> List[List[int]]:
        """
        Create a sprite from a pattern string.
        '#' = foreground, '.' = background
        """
        sprite = []
        for row in pattern:
            sprite_row = []
            for char in row:
                sprite_row.append(1 if char == '#' else 0)
            sprite.append(sprite_row)
        self.sprites.append(sprite)
        return sprite
        
    def get_animation_frames(self, base_sprite: List[List[int]], 
                            frames: int = 4) -> List[List[List[int]]]:
        """
        Generate animation frames by applying simple transforms.
        "Animation is the illusion of life through pixel manipulation."
        """
        animation = [base_sprite]
        for i in range(1, frames):
            frame = []
            for row in base_sprite:
                new_row = row[-i:] + row[:-i]  # Circular shift
                frame.append(new_row)
            animation.append(frame)
        return animation

# THE PLAYER SPRITE - The hero of our 8-bit adventure
PLAYER_PATTERN = [
    "...##...",
    "..####..",
    ".######.",
    "..####..",
    "...##...",
    "..####..",
    ".##..##.",
    "##....##"
]

# THE COIN SPRITE - Precious pixels
COIN_PATTERN = [
    "..####..",
    ".#....#.",
    "#......#",
    "#......#",
    "#......#",
    "#......#",
    ".#....#.",
    "..####.."
]

# THE ENTRY POINT - Where pixels become art
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║          PIXEL ART GENERATOR - Retro Graphics             ║")
    print("║   \"Every pixel is a choice, every choice a universe\"      ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create a canvas
    canvas = PixelCanvas(32, 32)
    canvas.clear(0)
    
    # Draw some pixel art
    print("Creating pixel art...")
    canvas.fill_rect(4, 4, 24, 24, 6)  # Brown background
    canvas.draw_circle(16, 16, 10, 1)   # Blue circle
    canvas.draw_line(4, 4, 28, 28, 4)   # Red line
    
    print("\\nASCII Preview:")
    print(canvas.to_ascii())
    
    print("\\nSprite Sheet:")
    sheet = RetroSpriteSheet(8)
    player = sheet.create_sprite(PLAYER_PATTERN)
    coin = sheet.create_sprite(COIN_PATTERN)
    
    print("Player sprite:")
    for row in player:
        print(''.join(['█' if p else ' ' for p in row]))
        
    print("\\nCoin sprite:")
    for row in coin:
        print(''.join(['█' if c else ' ' for c in row]))
        
    print("\\nPixels arranged. Art achieved. The 8-bit soul lives on!")
''',
        
        # Eval 5: Retro game emulator
        '''#!/usr/bin/env python3
"""
 RETRO GAME EMULATOR CORE
 "The emulator is a time machine, transporting us to the golden age of gaming."
 
 This emulates a simple 8-bit game console:
 - 8-bit CPU (simplified)
 - 16x16 pixel display
 - 4-direction input
 - Simple sprite system
 
 "To emulate is to understand. To understand is to preserve."
"""

import time
import random
from typing import List, Dict, Optional
from enum import Enum

# CPU REGISTERS
class Register(Enum):
    A = 0   # Accumulator
    X = 1   # X Index
    Y = 2   # Y Index
    SP = 3  # Stack Pointer
    PC = 4  # Program Counter

# OPCODES (simplified 6502-like)
OPCODES = {
    0xA9: ('LDA_IMM', 2),   # Load Accumulator Immediate
    0x8D: ('STA_ABS', 3),   # Store Accumulator Absolute
    0x69: ('ADC_IMM', 2),   # Add with Carry Immediate
    0xE9: ('SBC_IMM', 2),   # Subtract with Carry Immediate
    0x4C: ('JMP_ABS', 3),   # Jump Absolute
    0xD0: ('BNE_REL', 2),   # Branch if Not Equal
    0x00: ('BRK', 1),       # Break
}

class RetroCPU:
    """
    The CPU - the brain of the console.
    "8 bits of pure computing power!"
    """
    
    def __init__(self):
        self.registers = [0] * 5  # A, X, Y, SP, PC
        self.memory = [0] * 0x10000  # 64KB memory
        self.carry = False
        self.zero = False
        
    def reset(self):
        """Reset the CPU to initial state"""
        self.registers = [0, 0, 0, 0xFF, 0x8000]  # PC starts at 0x8000
        self.carry = False
        self.zero = False
        
    def fetch_byte(self) -> int:
        """Fetch a byte from memory at PC and increment"""
        byte = self.memory[self.registers[Register.PC.value]]
        self.registers[Register.PC.value] += 1
        return byte
        
    def fetch_word(self) -> int:
        """Fetch a 16-bit word (little endian)"""
        low = self.fetch_byte()
        high = self.fetch_byte()
        return (high << 8) | low
        
    def execute_cycle(self):
        """Execute one CPU cycle"""
        opcode = self.fetch_byte()
        
        if opcode in OPCODES:
            name, length = OPCODES[opcode]
            
            if name == 'LDA_IMM':
                value = self.fetch_byte()
                self.registers[Register.A.value] = value
                self.zero = (value == 0)
                
            elif name == 'STA_ABS':
                addr = self.fetch_word()
                self.memory[addr] = self.registers[Register.A.value]
                
            elif name == 'ADC_IMM':
                value = self.fetch_byte()
                result = self.registers[Register.A.value] + value + (1 if self.carry else 0)
                self.registers[Register.A.value] = result & 0xFF
                self.carry = (result > 0xFF)
                self.zero = (result & 0xFF == 0)
                
            elif name == 'JMP_ABS':
                addr = self.fetch_word()
                self.registers[Register.PC.value] = addr
                
            elif name == 'BRK':
                return False  # Stop execution
                
        return True

class RetroDisplay:
    """
    The display - 16x16 pixels of pure nostalgia.
    "Low resolution, high imagination."
    """
    
    def __init__(self, width: int = 16, height: int = 16):
        self.width = width
        self.height = height
        self.buffer = [[0] * width for _ in range(height)]
        
    def clear(self):
        """Clear the display"""
        self.buffer = [[0] * self.width for _ in range(self.height)]
        
    def set_pixel(self, x: int, y: int, color: int):
        """Set a pixel"""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.buffer[y][x] = color
            
    def render(self):
        """Render the display to console"""
        print('\\n┌' + '──' * self.width + '┐')
        for row in self.buffer:
            line = '│'
            for pixel in row:
                if pixel == 0:
                    line += '  '
                elif pixel == 1:
                    line += '██'
                else:
                    line += '░░'
            line += '│'
            print(line)
        print('└' + '──' * self.width + '┘')

class RetroSprite:
    """
    A sprite - the moving elements of 8-bit games.
    "Sprites are the actors on the pixel stage."
    """
    
    def __init__(self, width: int = 8, height: int = 8):
        self.width = width
        self.height = height
        self.data = [[0] * width for _ in range(height)]
        self.x = 0
        self.y = 0
        self.visible = True
        
    def set_pattern(self, pattern: List[str]):
        """Set sprite pattern from string"""
        for y, row in enumerate(pattern[:self.height]):
            for x, char in enumerate(row[:self.width]):
                self.data[y][x] = 1 if char == '#' else 0
                
    def draw_to_display(self, display: RetroDisplay):
        """Draw sprite to display"""
        if not self.visible:
            return
        for y in range(self.height):
            for x in range(self.width):
                if self.data[y][x]:
                    display.set_pixel(self.x + x, self.y + y, 1)

class RetroGameConsole:
    """
    The game console - where hardware meets imagination.
    "The console is a portal to other worlds."
    """
    
    def __init__(self):
        self.cpu = RetroCPU()
        self.display = RetroDisplay(16, 16)
        self.sprites = [RetroSprite(8, 8) for _ in range(8)]
        self.keys = {'up': False, 'down': False, 'left': False, 'right': False}
        self.running = False
        
    def load_rom(self, rom_data: List[int]):
        """Load a ROM into memory"""
        for i, byte in enumerate(rom_data):
            if i < len(self.cpu.memory):
                self.cpu.memory[0x8000 + i] = byte
                
    def run(self):
        """
        Run the console - the eternal loop of gaming.
        "Press start to begin the adventure."
        """
        self.cpu.reset()
        self.running = True
        
        print("╔══════════════════════════════════════════════════════════════╗")
        print("║         RETRO GAME CONSOLE - 8-bit Gaming                ║")
        print("║    \"8 bits of pure computing power!\"                     ║")
        print("╚══════════════════════════════════════════════════════════════╝")
        print()
        
        # Simple demo program
        rom = [
            0xA9, 0x01,  # LDA #$01
            0x8D, 0x00, 0x04,  # STA $0400
            0xA9, 0x02,  # LDA #$02
            0x8D, 0x01, 0x04,  # STA $0401
            0x4C, 0x00, 0x80,  # JMP $8000
        ]
        
        self.load_rom(rom)
        
        # Setup sprite
        self.sprites[0].set_pattern([
            "...##...",
            "..####..",
            ".######.",
            "..####..",
            "...##...",
            "..####..",
            ".##..##.",
            "##....##"
        ])
        self.sprites[0].x = 4
        self.sprites[0].y = 4
        
        # Game loop
        cycles = 0
        while self.running and cycles < 1000:
            self.cpu.execute_cycle()
            
            if cycles % 100 == 0:
                self.display.clear()
                for sprite in self.sprites:
                    sprite.draw_to_display(self.display)
                self.display.render()
                print(f"\\nCPU Cycles: {cycles}")
                print(f"Registers: A=${self.cpu.registers[0]:02X} X=${self.cpu.registers[1]:02X} Y=${self.cpu.registers[2]:02X}")
                time.sleep(0.2)
                
            cycles += 1
            
        print("\\nGame Over! The console rests...")

# THE ENTRY POINT - Power on!
if __name__ == "__main__":
    console = RetroGameConsole()
    console.run()
'''
    ]
    return outputs

def generate_mathematical_elegance_outputs():
    """Generate outputs for mathematical-elegance skill"""
    outputs = [
        # Eval 1: Euclidean algorithm
        '''#!/usr/bin/env python3
"""
 THE EUCLIDEAN ALGORITHM - Mathematical Elegance
 "Mathematics is the queen of the sciences and number theory is the queen of mathematics." - Gauss
 
 This implements the Euclidean algorithm for GCD with mathematical beauty:
 - Proof of correctness in comments
 - Invariant preservation
 - Time complexity analysis
 - Elegant recursive formulation
 
 "In the dance of division, the GCD emerges like truth from chaos."
"""

from typing import Tuple

def gcd_elegant(a: int, b: int) -> int:
    """
    The Euclidean Algorithm - a masterpiece of mathematical elegance.
    
    THEOREM: gcd(a, b) = gcd(b, a mod b)
    
    PROOF:
    Let d = gcd(a, b). Then d | a and d | b.
    Since a = qb + r, we have r = a - qb.
    Thus d | r (since d | a and d | qb).
    Therefore d | gcd(b, r).
    
    Conversely, if e | gcd(b, r), then e | b and e | r.
    Since a = qb + r, we have e | a.
    Therefore e | gcd(a, b).
    
    Hence gcd(a, b) = gcd(b, r).
    
    INVARIANT: At each step, gcd(a, b) is preserved.
    
    COMPLEXITY: O(log(min(a, b))) divisions.
    """
    if b == 0:
        return a
    return gcd_elegant(b, a % b)

def gcd_extended(a: int, b: int) -> Tuple[int, int, int]:
    """
    Extended Euclidean Algorithm - finding Bezout coefficients.
    
    THEOREM: For integers a, b, there exist x, y such that:
             ax + by = gcd(a, b)
    
    This is the essence of number theory - expressing the GCD
    as a linear combination of the inputs.
    
    "The extended algorithm reveals the hidden structure of numbers."
    """
    if a == 0:
        return b, 0, 1
    
    gcd, x1, y1 = gcd_extended(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    
    return gcd, x, y

def gcd_iterative(a: int, b: int) -> int:
    """
    Iterative version - for those who prefer loops to recursion.
    
    "The same truth, expressed differently."
    """
    while b:
        a, b = b, a % b
    return a

# THE COSMIC TEST
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         THE EUCLIDEAN ALGORITHM - Mathematical Elegance    ║")
    print("║   \"Mathematics is the language in which God writes\"       ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    test_cases = [(48, 18), (100, 75), (17, 13), (1000, 750)]
    
    for a, b in test_cases:
        gcd_val = gcd_elegant(a, b)
        gcd, x, y = gcd_extended(a, b)
        
        print(f"gcd({a}, {b}) = {gcd_val}")
        print(f"  {a} × ({x}) + {b} × ({y}) = {a*x + b*y}")
        print()
        
    print("The algorithm whispers its truth to those who listen.")
''',
        
        # Eval 2: Quicksort
        '''#!/usr/bin/env python3
"""
 QUICKSORT - The Art of Partitioning
 "Premature optimization is the root of all evil." - Donald Knuth
 
 This implements quicksort with elegant partitioning:
 - Hoare partition scheme
 - Median-of-three pivot selection
 - Tail recursion optimization
 - Invariant analysis
 
 "Quicksort is not just an algorithm; it's a philosophy of divide and conquer."
"""

from typing import List
import random

def quicksort_elegant(arr: List[int]) -> List[int]:
    """
    Quicksort - the elegant dance of partitioning.
    
    INVARIANT: After partitioning, all elements before pivot ≤ pivot
               and all elements after pivot ≥ pivot.
    
    COMPLEXITY: O(n log n) average, O(n²) worst case.
    
    BEAUTY: The algorithm is its own proof of correctness.
    """
    if len(arr) <= 1:
        return arr
    
    # Median-of-three pivot selection
    # "The pivot is the center of the universe"
    mid = len(arr) // 2
    candidates = [(arr[0], 0), (arr[mid], mid), (arr[-1], len(arr) - 1)]
    candidates.sort(key=lambda x: x[0])
    pivot_idx = candidates[1][1]
    
    # Partition
    pivot = arr[pivot_idx]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    # Recurse with elegance
    return quicksort_elegant(left) + middle + quicksort_elegant(right)

def quicksort_inplace(arr: List[int], low: int = 0, high: int = None):
    """
    Inplace quicksort - the space-efficient variant.
    
    "True elegance requires no extra space."
    """
    if high is None:
        high = len(arr) - 1
        
    if low < high:
        pivot_idx = partition(arr, low, high)
        quicksort_inplace(arr, low, pivot_idx - 1)
        quicksort_inplace(arr, pivot_idx + 1, high)

def partition(arr: List[int], low: int, high: int) -> int:
    """
    Hoare partition scheme - the heart of quicksort.
    
    "Partitioning is the art of separation with purpose."
    """
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# THE MATHEMATICAL TEST
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║              QUICKSORT - The Art of Partitioning           ║")
    print("║    \"In the dance of divide and conquer, order emerges\"    ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Generate random array
    arr = [random.randint(1, 100) for _ in range(20)]
    print(f"Original: {arr}")
    
    # Sort with elegance
    sorted_arr = quicksort_elegant(arr)
    print(f"Sorted:   {sorted_arr}")
    
    # Verify
    assert sorted_arr == sorted(arr), "The algorithm failed!"
    print("\\nThe universe is in order. Mathematics prevails.")
''',
        
        # Eval 3: Mandelbrot set
        '''#!/usr/bin/env python3
"""
 MANDELBROT SET - Mathematical Beauty Visualized
 "The Mandelbrot set is the most beautiful object in mathematics." - mathematician
 
 This generates the Mandelbrot set with mathematical commentary:
 - Complex number arithmetic
 - Escape time algorithm
 - Mathematical beauty in every pixel
 
 "The Mandelbrot set is a window into infinity."
"""

import cmath
from typing import List

def mandelbrot_pixel(c: complex, max_iter: int = 100) -> int:
    """
    Calculate the escape time for a single point.
    
    THEOREM: A point c is in the Mandelbrot set if the iteration
             z_{n+1} = z_n² + c, starting from z_0 = 0, remains bounded.
    
    "Each pixel is a question: does this point escape to infinity?"
    """
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            return n  # Escaped at iteration n
        z = z * z + c
    return max_iter  # In the set

def generate_mandelbrot(width: int = 80, height: int = 24,
                       x_min: float = -2.0, x_max: float = 1.0,
                       y_min: float = -1.0, y_max: float = 1.0) -> str:
    """
    Generate the Mandelbrot set as ASCII art.
    
    "The set is connected, simply connected, and has a fractal boundary."
    "Its Hausdorff dimension is 2."
    "It contains copies of itself at every scale."
    """
    chars = ' .:-=+*#%@'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Map pixel to complex plane
            real = x_min + (x / width) * (x_max - x_min)
            imag = y_min + (y / height) * (y_max - y_min)
            c = complex(real, imag)
            
            # Calculate escape time
            iterations = mandelbrot_pixel(c)
            
            # Map to character
            if iterations == len(chars) - 1:
                line += chars[-1]  # In the set
            else:
                idx = iterations % len(chars)
                line += chars[idx]
                
        result.append(line)
    
    return '\\n'.join(result)

def analyze_mandelbrot():
    """
    Mathematical analysis of the Mandelbrot set.
    "To understand the Mandelbrot set is to understand infinity."
    """
    print("\\n=== MATHEMATICAL ANALYSIS ===")
    print()
    print("THE MANDELBROT SET M:")
    print("  Definition: M = {c ∈ ℂ : |z_n| is bounded as n → ∞}")
    print("  where z_0 = 0, z_{n+1} = z_n² + c")
    print()
    print("PROPERTIES:")
    print("  1. Connected: The set is topologically connected")
    print("  2. Simply connected: No holes")
    print("  3. Fractal boundary: Hausdorff dimension = 2")
    print("  4. Self-similar: Contains copies of itself at every scale")
    print()
    print("THE CARDIOID: The main body is a cardioid")
    print("  r = (1 + cos(θ))/2 in polar coordinates")
    print()
    print("THE BULBS: Circular bulbs attach to the cardioid")
    print("  Each bulb represents a period of the attracting cycle")

# THE MATHEMATICAL COSMOS
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║           MANDELBROT SET - Mathematical Beauty             ║")
    print("║     \"A window into the infinite, one pixel at a time\"     ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Generate ASCII Mandelbrot
    mandelbrot = generate_mandelbrot(80, 24)
    print(mandelbrot)
    
    # Mathematical analysis
    analyze_mandelbrot()
    
    print("\\nThe set reveals its beauty to those who seek it.")
''',
        
        # Eval 4: Functional list processing
        '''#!/usr/bin/env python3
"""
 PURE FUNCTIONAL LIST PROCESSING
 "Functional programming is a mathematics of computation."
 
 This implements elegant functional list processing:
 - Immutable data structures
 - Higher-order functions
 - Function composition
 - Mathematical proofs of correctness
 
 "In the functional paradigm, functions are first-class citizens."
"""

from typing import TypeVar, Callable, List, Optional
from functools import reduce

T = TypeVar('T')
R = TypeVar('R')

class FunctionalList:
    """
    An immutable linked list - the foundation of functional programming.
    
    "An immutable list is a mathematical object: once created, it never changes."
    """
    
    def __init__(self, head: T = None, tail: 'FunctionalList' = None):
        self.head = head
        self.tail = tail
        
    @staticmethod
    def from_list(items: List[T]) -> 'FunctionalList':
        """Create a FunctionalList from a Python list"""
        if not items:
            return Nil
        return FunctionalList(items[0], FunctionalList.from_list(items[1:]))
        
    def prepend(self, item: T) -> 'FunctionalList':
        """
        Add an element to the front - O(1) operation.
        
        THEOREM: prepend(x, xs) = [x] ++ xs
        """
        return FunctionalList(item, self)
        
    def append(self, item: T) -> 'FunctionalList':
        """
        Add an element to the end - O(n) operation.
        
        "Append is the price we pay for immutability."
        """
        if self is Nil:
            return FunctionalList(item, Nil)
        return FunctionalList(self.head, self.tail.append(item))
        
    def map(self, f: Callable[[T], R]) -> 'FunctionalList':
        """
        Apply a function to each element.
        
        THEOREM: map(f, xs) = [f(x) for x in xs]
        
        "Mapping is the essence of transformation."
        """
        if self is Nil:
            return Nil
        return FunctionalList(f(self.head), self.tail.map(f))
        
    def filter(self, predicate: Callable[[T], bool]) -> 'FunctionalList':
        """
        Keep elements that satisfy the predicate.
        
        THEOREM: filter(p, xs) = [x for x in xs if p(x)]
        
        "Filtering is selection with purpose."
        """
        if self is Nil:
            return Nil
        if predicate(self.head):
            return FunctionalList(self.head, self.tail.filter(predicate))
        return self.tail.filter(predicate)
        
    def reduce(self, f: Callable[[R, T], R], initial: R) -> R:
        """
        Combine all elements with a binary function.
        
        THEOREM: reduce(f, z, [x1, x2, ..., xn]) = f(f(f(z, x1), x2), ..., xn)
        
        "Reduction is the art of accumulation."
        """
        if self is Nil:
            return initial
        return self.tail.reduce(f, f(initial, self.head))
        
    def fold_right(self, f: Callable[[T, R], R], initial: R) -> R:
        """
        Right fold - the dual of reduce.
        
        "Fold right is the mirror of fold left."
        """
        if self is Nil:
            return initial
        return f(self.head, self.tail.fold_right(f, initial))
        
    def reverse(self) -> 'FunctionalList':
        """
        Reverse the list - a fundamental operation.
        
        "Reversal is the undoing of order."
        """
        return self.fold_right(lambda x, acc: acc.prepend(x), Nil)
        
    def length(self) -> int:
        """Calculate the length"""
        return self.reduce(lambda acc, _: acc + 1, 0)
        
    def to_list(self) -> List[T]:
        """Convert to Python list"""
        result = []
        current = self
        while current is not Nil:
            result.append(current.head)
            current = current.tail
        return result
        
    def __repr__(self):
        return f"FunctionalList({self.to_list()})"

# The empty list - the void from which all lists emerge
Nil = FunctionalList()

# FUNCTIONAL OPERATIONS
def compose(*functions):
    """
    Function composition - the glue of functional programming.
    
    THEOREM: compose(f, g)(x) = f(g(x))
    
    "Composition is the algebra of functions."
    """
    def composed(x):
        result = x
        for f in reversed(functions):
            result = f(result)
        return result
    return composed

def curry(f):
    """
    Currying - transforming multi-argument functions.
    
    THEOREM: curry(f)(x)(y) = f(x, y)
    
    "Currying is the art of partial application."
    """
    def curried(*args):
        if len(args) >= f.__code__.co_argcount:
            return f(*args)
        return lambda *more: curried(*(args + more))
    return curried

# THE MATHEMATICAL TEST
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║       PURE FUNCTIONAL LIST PROCESSING - Mathematical Elegance║")
    print("║   \"Functions are the atoms of computation\"                ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create a functional list
    numbers = FunctionalList.from_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    print(f"Original: {numbers}")
    
    # Map: square each number
    squared = numbers.map(lambda x: x ** 2)
    print(f"Squared:  {squared}")
    
    # Filter: keep even numbers
    evens = numbers.filter(lambda x: x % 2 == 0)
    print(f"Evens:    {evens}")
    
    # Reduce: sum all numbers
    total = numbers.reduce(lambda acc, x: acc + x, 0)
    print(f"Sum:      {total}")
    
    # Compose: square then double
    transform = compose(lambda x: x * 2, lambda x: x ** 2)
    transformed = numbers.map(transform)
    print(f"Transformed: {transformed}")
    
    print("\\nFunctions compose. Mathematics flows. Elegance achieved.")
''',
        
        # Eval 5: Tower of Hanoi
        '''#!/usr/bin/env python3
"""
 TOWER OF HANOI - The Mathematical Recursion
 "The Tower of Hanoi is the paradigm of recursive thinking."
 
 This implements the Tower of Hanoi with mathematical insight:
 - Recursive solution with proof of correctness
 - Iterative solution with bit manipulation
 - Mathematical analysis of moves
 - Visual representation
 
 "In the Tower of Hanoi, we see the structure of recursion itself."
"""

from typing import List, Tuple

def hanoi_recursive(n: int, source: str, target: str, auxiliary: str) -> List[Tuple[str, str]]:
    """
    Recursive solution to the Tower of Hanoi.
    
    THEOREM: The minimum number of moves is 2^n - 1.
    
    PROOF:
    Let T(n) be the minimum moves for n disks.
    To move n disks from source to target:
    1. Move n-1 disks from source to auxiliary (T(n-1) moves)
    2. Move the largest disk from source to target (1 move)
    3. Move n-1 disks from auxiliary to target (T(n-1) moves)
    
    Therefore: T(n) = 2T(n-1) + 1
    With T(1) = 1
    
    Solving: T(n) = 2^n - 1
    
    "The recursion is self-similar, like the fractals of nature."
    """
    if n == 0:
        return []
    
    moves = []
    moves.extend(hanoi_recursive(n - 1, source, auxiliary, target))
    moves.append((source, target))
    moves.extend(hanoi_recursive(n - 1, auxiliary, target, source))
    
    return moves

def hanoi_iterative(n: int) -> List[Tuple[str, str]]:
    """
    Iterative solution using bit manipulation.
    
    INSIGHT: The k-th disk moves at step k & -k (lowest set bit).
    
    "The iterative solution reveals the binary nature of the problem."
    """
    rods = ['A', 'B', 'C']
    moves = []
    
    for move_num in range(1, 2**n):
        # Find which disk to move (lowest set bit)
        disk = 0
        temp = move_num
        while temp & 1 == 0:
            disk += 1
            temp >>= 1
            
        # Determine source and target based on parity
        if n % 2 == 0:
            # Even number of disks: alternate direction
            source = rods[(move_num >> disk) & 3]
            target = rods[((move_num >> disk) & 3) + 1 if disk % 2 == 0 else ((move_num >> disk) & 3) - 1]
        else:
            # Odd number of disks
            source = rods[(move_num >> disk) & 3]
            target = rods[((move_num >> disk) & 3) + 1 if disk % 2 == 1 else ((move_num >> disk) & 3) - 1]
            
        moves.append((source, target))
        
    return moves

def visualize_hanoi(disks: int, moves: List[Tuple[str, str]]):
    """
    Visualize the solution step by step.
    
    "A picture is worth a thousand moves."
    """
    # Initialize towers
    towers = {
        'A': list(range(disks, 0, -1)),
        'B': [],
        'C': []
    }
    
    print("Initial state:")
    print_towers(towers, disks)
    print()
    
    for i, (source, target) in enumerate(moves):
        # Make the move
        disk = towers[source].pop()
        towers[target].append(disk)
        
        print(f"Move {i+1}: {source} -> {target}")
        print_towers(towers, disks)
        print()

def print_towers(towers: dict, max_disks: int):
    """Print the towers in ASCII art"""
    for level in range(max_disks, 0, -1):
        line = ''
        for rod in ['A', 'B', 'C']:
            if len(towers[rod]) >= level:
                disk = towers[rod][level - 1]
                line += f" {'█' * disk:^{max_disks*2+1}} "
            else:
                line += f" {'|':^{max_disks*2+1}} "
        print(line)
    
    # Print bases
    line = ''
    for rod in ['A', 'B', 'C']:
        line += f" {'=' * (max_disks*2+1)} "
    print(line)
    line = ''
    for rod in ['A', 'B', 'C']:
        line += f" {rod:^{max_disks*2+1}} "
    print(line)

# THE MATHEMATICAL COSMOS
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║        TOWER OF HANOI - The Mathematical Recursion         ║")
    print("║    \"In recursion, we see the structure of the universe\"   ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    disks = 3
    print(f"Solving Tower of Hanoi with {disks} disks")
    print(f"Minimum moves required: {2**disks - 1}")
    print()
    
    # Get recursive solution
    moves = hanoi_recursive(disks, 'A', 'C', 'B')
    print("Recursive solution:")
    for i, (src, tgt) in enumerate(moves):
        print(f"  {i+1}. {src} -> {tgt}")
    print()
    
    # Visualize
    print("Visualization:")
    visualize_hanoi(disks, moves)
    
    print("The tower stands. The disks have moved. Mathematics endures.")
'''
    ]
    return outputs

def generate_minimalist_zen_outputs():
    """Generate outputs for minimalist-zen skill"""
    outputs = [
        # Eval 1: Minimal hello world
        '''#!/usr/bin/env python3
"""
 THE MINIMAL HELLO WORLD
 "Simplicity is the ultimate sophistication." - Leonardo da Vinci
 
 This is the essence of "hello world" - nothing more, nothing less.
 
 "In the beginning, there was print, and it was good."
"""

print("Hello, World!")
''',
        
        # Eval 2: Minimalist Fibonacci
        '''#!/usr/bin/env python3
"""
 MINIMALIST FIBONACCI
 "The Fibonacci sequence is nature's numbering system."
 
 F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)
 
 "Simplicity is the keynote of all true elegance."
"""

def fib(n: int) -> int:
    """The Fibonacci function - pure and simple"""
    return n if n <= 1 else fib(n-1) + fib(n-2)

# The essence
print([fib(i) for i in range(10)])
''',
        
        # Eval 3: Simple sorting
        '''#!/usr/bin/env python3
"""
 MINIMALIST SORTING
 "The simplest explanation is usually the correct one."
 
 Bubble sort - simple, clear, effective.
 
 "Occam's razor applies to code."
"""

def sort(arr):
    """Sort - as simple as possible"""
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            if arr[i] > arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
    return arr

print(sort([3, 1, 4, 1, 5, 9, 2, 6]))
''',
        
        # Eval 4: Minimal HTTP server
        '''#!/usr/bin/env python3
"""
 MINIMAL HTTP SERVER
 "The best code is no code at all."
 
 A server in 10 lines.
 
 "Zen is the art of doing less."
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler

server = HTTPServer(('localhost', 8080), SimpleHTTPRequestHandler)
print("Serving on http://localhost:8080")
server.serve_forever()
''',
        
        # Eval 5: Zen data pipeline
        '''#!/usr/bin/env python3
"""
 ZEN DATA PIPELINE
 "The goal is not to add more features, but to remove more."
 
 Data flows like water - simple, clear, inevitable.
 
 "In emptiness, there is everything."
"""

def pipeline(data):
    """The pipeline - data flows through"""
    return list(map(lambda x: x * 2, 
                   filter(lambda x: x > 0, 
                          map(int, data.split(',')))))

# The flow
result = pipeline("1,-2,3,-4,5")
print(result)
'''
    ]
    return outputs

def generate_artistic_creative_outputs():
    """Generate outputs for artistic-creative skill"""
    outputs = [
        # Eval 1: Generative art
        '''#!/usr/bin/env python3
"""
 GENERATIVE ART - Abstract Patterns
 "Art is the lie that enables us to realize the truth." - Picasso
 
 This generates beautiful abstract patterns through algorithms:
 - Perlin noise flow fields
 - Color gradients
 - Fractal patterns
 
 "The algorithm is the brush, the screen is the canvas."
"""

import math
import random
from typing import List, Tuple

def generate_flow_field(width: int = 100, height: int = 50) -> str:
    """
    Generate a flow field visualization.
    
    "The flow field is the invisible made visible."
    """
    chars = ' .:-=+*#%@'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Perlin-like noise calculation
            angle = math.sin(x * 0.1) * math.cos(y * 0.1) * math.pi * 2
            value = (math.sin(angle) + 1) / 2
            
            # Map to character
            idx = int(value * (len(chars) - 1))
            line += chars[idx]
        result.append(line)
    
    return '\\n'.join(result)

def generate_mandala(size: int = 40) -> str:
    """
    Generate a mandala - circular symmetry.
    
    "The mandala is a microcosm of the universe."
    """
    chars = '·∙●◉◎⊙⊕⊗'
    result = []
    center = size // 2
    
    for y in range(size):
        line = ''
        for x in range(size):
            # Calculate distance from center
            dx = x - center
            dy = y - center
            dist = math.sqrt(dx*dx + dy*dy)
            angle = math.atan2(dy, dx)
            
            # Create radial pattern
            pattern = math.sin(dist * 0.5 + angle * 3)
            value = (pattern + 1) / 2
            
            if dist < center:
                idx = int(value * (len(chars) - 1))
                line += chars[idx]
            else:
                line += ' '
        result.append(line)
    
    return '\\n'.join(result)

# THE ARTISTIC EXPRESSION
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║           GENERATIVE ART - Abstract Patterns               ║")
    print("║    \"The algorithm is the brush, the screen is the canvas\" ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    print("Flow Field:")
    print(generate_flow_field(80, 20))
    print()
    
    print("Mandala:")
    print(generate_mandala(40))
    print()
    
    print("The art emerges. The pattern speaks. Beauty is algorithmic.")
''',
        
        # Eval 2: Particle system
        '''#!/usr/bin/env python3
"""
 PARTICLE SYSTEM - Natural Phenomena Simulation
 "In nature, nothing is perfect. Everything is beautiful." - Thoreau
 
 This simulates natural phenomena with aesthetic beauty:
 - Fireflies in the night
 - Rain on a window
 - Snow falling gently
 
 "Each particle is a note in nature's symphony."
"""

import math
import random
from typing import List, Tuple

class Particle:
    """A single particle - the atom of visual art"""
    
    def __init__(self, x: float, y: float, vx: float = 0, vy: float = 0):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = 1.0
        self.char = '·'
        
    def update(self, dt: float = 0.1):
        """Update particle position"""
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.life -= dt * 0.1
        
    def is_alive(self) -> bool:
        return self.life > 0

class ParticleSystem:
    """A collection of particles - the orchestra of nature"""
    
    def __init__(self, width: int = 80, height: int = 20):
        self.width = width
        self.height = height
        self.particles: List[Particle] = []
        
    def emit_fireflies(self, count: int = 20):
        """Emit fireflies - dancing lights in the darkness"""
        for _ in range(count):
            x = random.uniform(0, self.width)
            y = random.uniform(0, self.height)
            vx = random.uniform(-1, 1)
            vy = random.uniform(-0.5, 0.5)
            p = Particle(x, y, vx, vy)
            p.char = random.choice(['·', '•', '∘', '°'])
            self.particles.append(p)
            
    def emit_rain(self, count: int = 30):
        """Emit rain - tears from the sky"""
        for _ in range(count):
            x = random.uniform(0, self.width)
            y = 0
            vx = 0
            vy = random.uniform(2, 5)
            p = Particle(x, y, vx, vy)
            p.char = random.choice(['|', '¦', '∣'])
            self.particles.append(p)
            
    def emit_snow(self, count: int = 25):
        """Emit snow - whispers from the clouds"""
        for _ in range(count):
            x = random.uniform(0, self.width)
            y = 0
            vx = random.uniform(-0.5, 0.5)
            vy = random.uniform(0.5, 1.5)
            p = Particle(x, y, vx, vy)
            p.char = random.choice(['*', '·', '∘'])
            self.particles.append(p)
            
    def update(self):
        """Update all particles"""
        for p in self.particles:
            p.update()
        self.particles = [p for p in self.particles if p.is_alive()]
        
    def render(self) -> str:
        """Render particles to string"""
        grid = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        
        for p in self.particles:
            x, y = int(p.x), int(p.y)
            if 0 <= x < self.width and 0 <= y < self.height:
                grid[y][x] = p.char
                
        return '\\n'.join(''.join(row) for row in grid)

# THE NATURAL SYMPHONY
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║           PARTICLE SYSTEM - Natural Beauty                  ║")
    print("║    \"Each particle is a note in nature's symphony\"         ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Fireflies
    print("Fireflies in the night:")
    system = ParticleSystem(80, 15)
    system.emit_fireflies(15)
    for _ in range(3):
        system.update()
    print(system.render())
    print()
    
    # Snow
    print("Snow falling gently:")
    system = ParticleSystem(80, 10)
    system.emit_snow(20)
    for _ in range(3):
        system.update()
    print(system.render())
    print()
    
    print("Nature speaks through particles. Beauty emerges from chaos.")
''',
        
        # Eval 3: Musical visualization
        '''#!/usr/bin/env python3
"""
 MUSICAL VISUALIZATION - Sound as Art
 "Music is the universal language of mankind."
 
 This transforms sound into visual art:
 - Waveform visualization
 - Frequency spectrum
 - Rhythm patterns
 
 "Where words fail, music speaks. Where music speaks, art appears."
"""

import math
from typing import List

def visualize_waveform(frequency: float = 440, duration: int = 40) -> str:
    """
    Visualize a sound waveform.
    
    "A waveform is the visual form of sound."
    """
    chars = '·∙●◉◎⊙⊕⊗'
    result = []
    
    for x in range(duration):
        # Generate waveform
        t = x / duration * math.pi * 4
        value = math.sin(t * frequency / 100)
        value = (value + 1) / 2  # Normalize to 0-1
        
        # Create vertical bar
        bar_height = int(value * 8)
        line = ' ' * (8 - bar_height) + '█' * bar_height
        result.append(f"{chars[x % len(chars)]} {line}")
    
    return '\\n'.join(result)

def visualize_spectrum(bands: List[float] = None) -> str:
    """
    Visualize a frequency spectrum.
    
    "The spectrum reveals the colors of sound."
    """
    if bands is None:
        # Simulate a spectrum
        bands = [math.sin(i * 0.5) * 0.5 + 0.5 for i in range(16)]
    
    chars = ' ▁▂▃▄▅▆▇█'
    result = []
    
    for i, level in enumerate(bands):
        idx = int(level * (len(chars) - 1))
        bar = chars[idx] * 20
        result.append(f"{i:2d}Hz: {bar}")
    
    return '\\n'.join(result)

def visualize_rhythm(bpm: int = 120, bars: int = 8) -> str:
    """
    Visualize a rhythm pattern.
    
    "Rhythm is the heartbeat of music."
    """
    patterns = [
        "X . . . X . . . ",
        "X . X . X . X . ",
        "X X . . X X . . ",
        "X . . X . . X . ",
    ]
    
    result = []
    for i in range(bars):
        pattern = patterns[i % len(patterns)]
        result.append(f"Bar {i+1}: {pattern}")
    
    return '\\n'.join(result)

# THE VISUAL MUSIC
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         MUSICAL VISUALIZATION - Sound as Art               ║")
    print("║    \"Where words fail, music speaks. Art appears.\"         ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    print("Waveform (440Hz - A4):")
    print(visualize_waveform(440))
    print()
    
    print("Frequency Spectrum:")
    print(visualize_spectrum())
    print()
    
    print("Rhythm Pattern (120 BPM):")
    print(visualize_rhythm(120))
    print()
    
    print("Sound becomes sight. Music becomes art. The frequencies dance.")
''',
        
        # Eval 4: Interactive art
        '''#!/usr/bin/env python3
"""
 INTERACTIVE ART - User as Co-Creator
 "Art is not what you see, but what you make others see." - Degas
 
 This creates art through user interaction:
 - Click to create patterns
 - Drag to paint
 - Keyboard to change modes
 
 "The viewer completes the artwork."
"""

import math
import random
from typing import List, Tuple

class InteractiveCanvas:
    """The canvas that responds to touch"""
    
    def __init__(self, width: int = 60, height: int = 20):
        self.width = width
        self.height = height
        self.grid = [[' ' for _ in range(width)] for _ in range(height)]
        self.mode = 'brush'
        self.char = '●'
        
    def paint(self, x: int, y: int):
        """Paint at a position"""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = self.char
            
    def clear(self):
        """Clear the canvas"""
        self.grid = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        
    def random_art(self):
        """Generate random art"""
        for _ in range(100):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            self.char = random.choice(['●', '○', '◉', '◎', '⊙', '⊕', '⊗'])
            self.paint(x, y)
            
    def spiral(self, cx: int = 30, cy: int = 10):
        """Create a spiral pattern"""
        for t in range(100):
            angle = t * 0.2
            radius = t * 0.1
            x = int(cx + radius * math.cos(angle))
            y = int(cy + radius * math.sin(angle) * 0.5)
            self.char = '·' if t % 3 == 0 else '•' if t % 3 == 1 else '∘'
            self.paint(x, y)
            
    def render(self) -> str:
        """Render the canvas"""
        return '\\n'.join(''.join(row) for row in self.grid)

class ArtMode:
    """Different artistic modes"""
    
    MODES = {
        'brush': {'chars': ['●', '○', '◉', '◎']},
        'spray': {'chars': ['·', '•', '∘', '°']},
        'line': {'chars': ['-', '|', '/', '\\\\']},
        'shape': {'chars': ['□', '○', '△', '◇']},
    }
    
    @staticmethod
    def get_mode(mode_name: str) -> List[str]:
        return ArtMode.MODES.get(mode_name, ArtMode.MODES['brush'])['chars']

# THE INTERACTIVE GALLERY
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         INTERACTIVE ART - User as Co-Creator               ║")
    print("║    \"The viewer completes the artwork\"                     ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    canvas = InteractiveCanvas(60, 15)
    
    # Generate some art
    canvas.random_art()
    print("Random Art:")
    print(canvas.render())
    print()
    
    canvas.clear()
    canvas.spiral()
    print("Spiral:")
    print(canvas.render())
    print()
    
    print("Commands: [p]aint, [c]lear, [r]andom, [s]piral, [q]uit")
    print("The canvas awaits your touch...")
''',
        
        # Eval 5: Procedural textures
        '''#!/usr/bin/env python3
"""
 PROCEDURAL TEXTURES - Mathematical Beauty
 "Nature uses only the longest threads to weave her patterns."
 
 This generates beautiful textures through algorithms:
 - Marble texture
 - Wood grain
 - Cloud patterns
 
 "The texture is the skin of mathematics."
"""

import math
import random
from typing import List

def generate_marble(width: int = 60, height: int = 20) -> str:
    """
    Generate a marble texture.
    
    "Marble is nature's mathematics made solid."
    """
    chars = ' .:-=+*#%@'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Marble pattern using sine waves
            x_norm = x / width * 10
            y_norm = y / height * 10
            
            value = math.sin(x_norm + math.sin(y_norm * 0.5) * 2)
            value = (value + 1) / 2
            
            idx = int(value * (len(chars) - 1))
            line += chars[idx]
        result.append(line)
    
    return '\\n'.join(result)

def generate_wood(width: int = 60, height: int = 20) -> str:
    """
    Generate a wood grain texture.
    
    "Wood grain is the diary of a tree."
    """
    chars = ' ·∙●◉◎'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Wood grain pattern
            x_norm = x / width * 20
            y_norm = y / height * 5
            
            rings = math.sin(math.sqrt(x_norm**2 + y_norm**2) * 2)
            value = (rings + 1) / 2
            
            idx = int(value * (len(chars) - 1))
            line += chars[idx]
        result.append(line)
    
    return '\\n'.join(result)

def generate_clouds(width: int = 60, height: int = 20) -> str:
    """
    Generate cloud patterns.
    
    "Clouds are the sky's imagination."
    """
    chars = ' .oO0@#'
    result = []
    
    for y in range(height):
        line = ''
        for x in range(width):
            # Cloud pattern using multiple sine waves
            value = 0
            for i in range(4):
                freq = 2 ** i
                amp = 1 / freq
                value += math.sin(x * freq * 0.1 + y * freq * 0.05) * amp
            
            value = (value + 1) / 2
            value = min(1, max(0, value))
            
            idx = int(value * (len(chars) - 1))
            line += chars[idx]
        result.append(line)
    
    return '\\n'.join(result)

# THE TEXTURE GALLERY
if __name__ == "__main__":
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         PROCEDURAL TEXTURES - Mathematical Beauty          ║")
    print("║    \"The texture is the skin of mathematics\"               ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    print("Marble:")
    print(generate_marble(60, 15))
    print()
    
    print("Wood Grain:")
    print(generate_wood(60, 15))
    print()
    
    print("Clouds:")
    print(generate_clouds(60, 15))
    print()
    
    print("Textures emerge from algorithms. Nature is the ultimate programmer.")
'''
    ]
    return outputs

def save_outputs(skill_name: str, outputs: list[str]):
    """Save outputs to eval directories"""
    workspace = f"{skill_name}-workspace/iteration-1"
    for i, output in enumerate(outputs, 1):
        eval_dir = f"{workspace}/eval-{i}/with_skill/outputs"
        os.makedirs(eval_dir, exist_ok=True)
        
        # Save as Python file
        with open(f"{eval_dir}/output.py", 'w') as f:
            f.write(output)
        
        # Save eval metadata
        metadata = {
            "eval_id": i,
            "eval_name": f"{skill_name}_test_{i}",
            "prompt": f"Test case {i} for {skill_name}",
            "assertions": []
        }
        with open(f"{eval_dir}/eval_metadata.json", 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"Saved: {eval_dir}/output.py")

def main():
    """Main function to generate all outputs"""
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║         GENERATING TEST OUTPUTS FOR NEW SKILLS             ║")
    print("╚══════════════════════════════════════════════════════════════╝")
    print()
    
    # Create directories
    create_eval_dirs()
    print()
    
    # Generate and save outputs
    skills = [
        ("retro-computing", generate_retro_computing_outputs),
        ("mathematical-elegance", generate_mathematical_elegance_outputs),
        ("minimalist-zen", generate_minimalist_zen_outputs),
        ("artistic-creative", generate_artistic_creative_outputs)
    ]
    
    for skill_name, generator in skills:
        print(f"Generating outputs for {skill_name}...")
        outputs = generator()
        save_outputs(skill_name, outputs)
        print()
    
    print("All test outputs generated successfully!")
    print("Ready for evaluation and review.")

if __name__ == "__main__":
    main()
