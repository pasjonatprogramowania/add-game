import pygame
import random
import math
import time

# --- KONFIGURACJA I STAŁE ---
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 800
FPS = 60

# Modyfikatory gry (Tribulations)
GAME_MODIFIERS = {
    "DOUBLE_COOLDOWN": {"name": "2x Cooldown", "active": False, "desc": "Cooldowns sa 2x dluzsze"},
    "FAST_BALLS": {"name": "Szybkie kulki", "active": False, "desc": "Kulki spadaja szybciej"},
    "NO_MULTIPLIERS": {"name": "Bez mnoznikow", "active": False, "desc": "Mnozniki nie dzialaja"},
    "EXTRA_DANGEROUS": {"name": "Wiecej niebezp.", "active": False, "desc": "25% szans na dangerous"},
    "HALF_EARNINGS": {"name": "Polowa zarobkow", "active": False, "desc": "Zarabiasz 50% mniej"},
    "DOUBLE_QUOTA": {"name": "2x Quota", "active": False, "desc": "Quota jest podwojona"},
}

# Kolory
WHITE = (255, 255, 255)
BLACK = (10, 10, 20)
GRAY = (50, 50, 50)
DARK_GRAY = (30, 30, 35)
RED = (220, 50, 50)
GREEN = (50, 220, 50)
BLUE = (50, 100, 220)
GOLD = (255, 215, 0)
PURPLE = (150, 50, 200)
CYAN = (50, 200, 200)
ORANGE = (255, 140, 0)
PINK = (255, 100, 150)
DARK_GREEN = (30, 100, 30)
BROWN = (139, 90, 43)
NEON_GREEN = (0, 255, 100)
NEON_PINK = (255, 0, 150)
NEON_BLUE = (0, 150, 255)

# Fizyka
GRAVITY = 0.35
FRICTION = 0.995
BOUNCINESS = 0.75
BALL_RADIUS = 10

# Piramida
PYRAMID_ROWS = 10  # Mniej rzędów bo większe
PEG_RADIUS = 14  # Większy radius dla tekstur
PEG_SPACING_X = 65  # Większe odstępy
PEG_SPACING_Y = 55
PYRAMID_START_Y = 160

# Sloty na dole
SLOT_COUNT = 13
SLOT_WIDTH = 55
SLOT_HEIGHT = 80

# Mechanika gry
ROUND_TIME = 60  # sekundy na rundę (dłuższy czas na 3 kulki)
QUOTA_INTERVAL = 5  # co ile rund sprawdzamy limit
BALLS_PER_ROUND = 3  # ile kulek na rundę
MAX_TREE_EARNINGS = 500  # górny limit dla drzewa

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("BALLIONAIRE - Gambling Edition")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 18)
big_font = pygame.font.SysFont("Arial", 32, bold=True)
huge_font = pygame.font.SysFont("Arial", 64, bold=True)
small_font = pygame.font.SysFont("Arial", 14)

# Ładowanie tekstur z folderu assets
PEG_TEXTURES = {}
ASSETS_PATH = "assets"
TEXTURE_SIZE = PEG_RADIUS * 2 + 4  # Rozmiar tekstury = średnica pega + margines

def make_circular(surface, border_color=WHITE, border_width=2):
    """Przycina obraz do okręgu z obramówką - szybka wersja"""
    size = surface.get_width()
    
    # Stwórz kołową maskę
    mask_surface = pygame.Surface((size, size), pygame.SRCALPHA)
    pygame.draw.circle(mask_surface, (255, 255, 255, 255), (size//2, size//2), size//2)
    
    # Stwórz wynik
    result = pygame.Surface((size, size), pygame.SRCALPHA)
    result.blit(surface, (0, 0))
    result.blit(mask_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    
    # Dodaj obramówkę
    pygame.draw.circle(result, border_color, (size//2, size//2), size//2, border_width)
    
    return result

def load_textures():
    import os
    for filename in os.listdir(ASSETS_PATH):
        if filename.endswith(".png"):
            name = filename.replace(".png", "")
            try:
                img = pygame.image.load(os.path.join(ASSETS_PATH, filename)).convert_alpha()
                # Skaluj do rozmiaru pega
                scaled = pygame.transform.smoothscale(img, (TEXTURE_SIZE, TEXTURE_SIZE))
                # Przytnij do okręgu
                circular = make_circular(scaled)
                PEG_TEXTURES[name] = circular
            except Exception as e:
                print(f"Nie udało się załadować {filename}: {e}")

load_textures()
print(f"Załadowano {len(PEG_TEXTURES)} tekstur w okręgach")


# --- OPISY BLOKÓW ---
BLOCK_DESCRIPTIONS = {
    # Movers
    "BUMPER": "BUMPER: Odbija pilke, +$50",
    "JUMP_ROPE": "JUMP ROPE: Odbija pilke do gory",
    "MUSHROOM": "MUSHROOM: Odbija do gory (cooldown)",
    "TELEPORTER": "TELEPORTER: Przenosi do drugiego portalu",
    "PARACHUTE": "PARACHUTE: Odwraca grawitacje przy dnie",
    "NEST": "NEST: Odbija pilke do gory",
    "CAVE": "CAVE: Tunel prowadzacy pilke",
    "BROOM": "BROOM: Pilka leci w linii prostej",
    # Earners
    "TREE": f"TREE: +$100-{MAX_TREE_EARNINGS}, wiecej z wiekiem",
    "ANCHOR": "ANCHOR: +$800 (tylko dolny rzad!)",
    "STOPWATCH": "STOPWATCH: +$100/s gdy aktywny",
    "WINDMILL": "WINDMILL: +$400 za uderzenie",
    "CACTUS": "CACTUS: +$400 gdy nie trafiona, niszczy pilke!",
    "BRICK": "BRICK: +$200, tworzy Coin Ball",
    "CHEESE": "CHEESE: +$200 + $20/wiek",
    "PINBALL": "PINBALL: +$200 za trafienie",
    "BUBBLE": "BUBBLE: +$150, znika po trafieniu",
    "INVESTMENT": "INVESTMENT: Pasywny dochod po trafieniu",
    # Holders
    "HUNGRY_MOUTH": "HUNGRY MOUTH: +$1600 za jedzenie",
    "WHALE": "WHALE: Przechowuje pilki, +$800/kazda",
    "PIGGY_BANK": "PIGGY BANK: Zbiera monety",
    "EGG_CARTON": "EGG CARTON: 8x buff gdy pelne (12 jajek)",
    "CHEF_PAN": "CHEF PAN: Laczy skladniki w przepisy",
    # Spawners
    "CAMPFIRE": "CAMPFIRE: Tworzy Fireball (3 ladunki)",
    "FIRECRACKER": "FIRECRACKER: Deszcz Fireballi!",
    "CHICKEN": "CHICKEN: Tworzy Egg Ball",
    "GHOST_SPAWNER": "GHOST SPAWNER: Tworzy Ghost Ball",
    "WATER_SPAWNER": "WATER SPAWNER: Tworzy Water Ball",
    "BOMB_GOBLIN": "BOMB GOBLIN: 15HP, wyrzuca Fireballe",
    # Limited
    "CANDLE": "CANDLE: Sasiedzi 2x gdy zapalona!",
    "REFRIGERATOR": "REFRIGERATOR: Pomija cooldown sąsiada",
    "JESTER": "JESTER: Przechowuje ladunki",
    # Multipliers
    "MULTIPLIER": "MULTIPLIER x2: Podwaja nastepne",
    "RAINBOW": "RAINBOW: +$50-$300 losowo",
    "MEGA_BUMPER": "MEGA BUMPER: Mocne odbicie, +$150",
    "DIAMOND": "DIAMOND: Gwarantowane +$200",
    "GLUE": "GLUE: Sasiedzi +1.1x",
    "MUSEUM": "MUSEUM: Sasiedzi zarabiaja wiecej",
    # Dangerous
    "BOMB": "BOMB: +$500 ale niszczy pilke!",
    "SKULL": "SKULL: -$100! Unikaj!",
    "MAGNET": "MAGNET: Przyciaga pilki, +$25",
    # Carriables (food)
    "BREAD": "BREAD: Jedzenie dla Hungry Mouth",
    "TOMATO": "TOMATO: Jedzenie dla Hungry Mouth",
    "EGGPLANT": "EGGPLANT: Jedzenie dla Hungry Mouth",
    "TORCH": "TORCH: Pilka staje sie Fireball",
    "SWORD": "SWORD: +$3 damage na ataki",
    "MAP": "MAP: Szansa na tajemnice",
    "HAT": "HAT: Podwaja Coin Balle",
    "CAMERA": "CAMERA: Fotografuje triggery",
}

# Ikony dla każdego typu pega (wyświetlane w okręgu)
PEG_ICONS = {
    # Movers
    "BUMPER": "B",
    "JUMP_ROPE": "J",
    "MUSHROOM": "M",
    "TELEPORTER": "T",
    "PARACHUTE": "P",
    "NEST": "N",
    "CAVE": "C",
    "BROOM": "Br",
    # Earners
    "TREE": "Tr",
    "ANCHOR": "A",
    "STOPWATCH": "S",
    "WINDMILL": "W",
    "CACTUS": "Ca",
    "BRICK": "Bk",
    "CHEESE": "Ch",
    "PINBALL": "Pb",
    "BUBBLE": "Bu",
    "INVESTMENT": "I$",
    "DIAMOND": "D",
    # Holders
    "HUNGRY_MOUTH": "HM",
    "WHALE": "Wh",
    "PIGGY_BANK": "PB",
    "EGG_CARTON": "EC",
    "CHEF_PAN": "CP",
    # Spawners
    "CAMPFIRE": "CF",
    "FIRECRACKER": "FC",
    "CHICKEN": "Ck",
    "GHOST_SPAWNER": "GS",
    "WATER_SPAWNER": "WS",
    "BOMB_GOBLIN": "BG",
    # Limited
    "CANDLE": "Cd",
    "REFRIGERATOR": "RF",
    "JESTER": "Je",
    # Multipliers
    "MULTIPLIER": "x2",
    "RAINBOW": "Rb",
    "MEGA_BUMPER": "MB",
    "GLUE": "Gl",
    "MUSEUM": "Mu",
    # Dangerous
    "BOMB": "Bo",
    "SKULL": "Sk",
    "MAGNET": "Mg",
    # Carriables
    "BREAD": "Bd",
    "TOMATO": "To",
    "EGGPLANT": "Ep",
    "TORCH": "Tc",
    "SWORD": "Sw",
    "MAP": "Mp",
    "HAT": "Ht",
    "CAMERA": "Cm",
}

# Wartości slotów (środek = mniej, krawędzie = więcej - jak w Plinko)
def generate_slot_values():
    # Kształt: krawędzie wyższe, środek niższy (małe kwoty 10-50)
    values = []
    center = SLOT_COUNT // 2
    for i in range(SLOT_COUNT):
        distance = abs(i - center)
        if distance == center:  # Skrajne
            values.append(50)
        elif distance >= center - 1:
            values.append(40)
        elif distance >= center - 2:
            values.append(30)
        elif distance >= center - 3:
            values.append(20)
        else:
            values.append(10)
    return values

SLOT_VALUES = generate_slot_values()


# --- KLASA PIŁKI ---
class Ball:
    def __init__(self, x, y, ball_type="NORMAL"):
        self.pos = pygame.math.Vector2(x, y)
        self.vel = pygame.math.Vector2(random.uniform(-0.5, 0.5), 0)
        self.radius = BALL_RADIUS
        self.active = True
        self.multiplier = 1
        self.trail = []
        self.glow = 0
        self.ball_type = ball_type  # NORMAL, FIREBALL, GHOST, COIN
        self.carrying = []  # Lista noszonych przedmiotów (BREAD, TORCH, etc)
        self.age = 0
        
    def update(self):
        # Grawitacja (Ghost ma odwróconą)
        if self.ball_type == "GHOST":
            self.vel.y -= GRAVITY * 0.5
        else:
            self.vel.y += GRAVITY
        self.vel *= FRICTION
        
        # Trail effect
        self.trail.append((int(self.pos.x), int(self.pos.y)))
        if len(self.trail) > 8:
            self.trail.pop(0)
        
        # Glow fade
        if self.glow > 0:
            self.glow -= 5
        
        # Aktualizacja pozycji
        self.pos += self.vel

        # Kolizje ze ścianami piramidy
        left_wall = SCREEN_WIDTH // 2 - (PYRAMID_ROWS * PEG_SPACING_X) // 2 - 30
        right_wall = SCREEN_WIDTH // 2 + (PYRAMID_ROWS * PEG_SPACING_X) // 2 + 30
        
        if self.pos.x < left_wall + self.radius:
            self.pos.x = left_wall + self.radius
            self.vel.x *= -0.7
        elif self.pos.x > right_wall - self.radius:
            self.pos.x = right_wall - self.radius
            self.vel.x *= -0.7

    def draw(self, surface):
        if not self.active:
            return
        
        # Kolor bazowany na typie piłki
        if self.ball_type == "FIREBALL":
            base_color = ORANGE
        elif self.ball_type == "GHOST":
            base_color = (200, 200, 255)  # Jasny niebieski
        elif self.ball_type == "COIN":
            base_color = GOLD
        elif self.ball_type == "WATER":
            base_color = (50, 150, 255)  # Niebieski wodny
        elif self.ball_type == "ROCK":
            base_color = (100, 80, 60)  # Brązowy
        elif self.ball_type == "EGG":
            base_color = (255, 250, 220)  # Kremowy
        elif self.ball_type == "FISH":
            base_color = (0, 180, 180)  # Morski
        else:
            base_color = GOLD if self.multiplier == 1 else NEON_PINK
        
        # Trail
        for i, (tx, ty) in enumerate(self.trail):
            alpha = int(255 * (i / len(self.trail)) * 0.3)
            size = int(self.radius * (i / len(self.trail)))
            if size > 0:
                trail_surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                pygame.draw.circle(trail_surf, (*base_color[:3], alpha), (size, size), size)
                surface.blit(trail_surf, (tx - size, ty - size))
        
        # Glow effect
        if self.glow > 0:
            glow_color = ORANGE if self.ball_type == "FIREBALL" else NEON_GREEN
            glow_surf = pygame.Surface((60, 60), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*glow_color[:3], min(self.glow, 100)), (30, 30), 25)
            surface.blit(glow_surf, (int(self.pos.x) - 30, int(self.pos.y) - 30))
        
        # Ball
        pygame.draw.circle(surface, base_color, (int(self.pos.x), int(self.pos.y)), self.radius)
        pygame.draw.circle(surface, WHITE, (int(self.pos.x) - 3, int(self.pos.y) - 3), 3)
        
        # Ikona dla specjalnych typów
        if self.ball_type == "FIREBALL":
            pygame.draw.circle(surface, RED, (int(self.pos.x), int(self.pos.y)), 4)
        elif self.ball_type == "GHOST":
            pygame.draw.circle(surface, WHITE, (int(self.pos.x), int(self.pos.y)), 4, 1)
        elif self.ball_type == "COIN":
            text = small_font.render("$", True, BLACK)
            surface.blit(text, (int(self.pos.x) - 4, int(self.pos.y) - 6))
        elif self.ball_type == "WATER":
            pygame.draw.circle(surface, (0, 100, 200), (int(self.pos.x), int(self.pos.y)), 4)
        elif self.ball_type == "EGG":
            pygame.draw.ellipse(surface, WHITE, (int(self.pos.x) - 3, int(self.pos.y) - 4, 6, 8))
        elif self.ball_type == "FISH":
            pygame.draw.polygon(surface, (0, 100, 100), [
                (self.pos.x - 4, self.pos.y),
                (self.pos.x + 4, self.pos.y - 3),
                (self.pos.x + 4, self.pos.y + 3)
            ])


# --- KLASA KOŁKA (PEG) ---
class Peg:
    def __init__(self, x, y, peg_type="NORMAL"):
        self.pos = pygame.math.Vector2(x, y)
        self.radius = PEG_RADIUS
        self.type = peg_type
        self.hit_flash = 0
        self.total_earned = 0
        self.age = 0  # System wieku
        self.charges = 0  # Ładunki dla limited triggers
        self.is_lit = False  # Dla Candle
        self.stored_balls = []  # Dla Whale
        self.cooldown = 0  # Czas odnowienia
        self.was_hit_this_round = False  # Dla Cactus
        self.setup_type()
        
    def setup_type(self):
        self.radius = PEG_RADIUS  # Reset
        # Movers
        if self.type == "NORMAL":
            self.color = (80, 80, 100)
            self.value = 0
        elif self.type == "BUMPER":
            self.color = BLUE
            self.value = 50
        elif self.type == "JUMP_ROPE":
            self.color = (200, 100, 50)
            self.value = 0
        elif self.type == "MUSHROOM":
            self.color = (200, 50, 50)
            self.value = 50
            self.cooldown = 0
        elif self.type == "TELEPORTER":
            self.color = CYAN
            self.value = 0
        elif self.type == "PARACHUTE":
            self.color = (100, 200, 200)
            self.value = 0
        # Earners
        elif self.type == "TREE":
            self.color = GREEN
            self.value = 100
        elif self.type == "ANCHOR":
            self.color = (100, 100, 150)
            self.value = 800
        elif self.type == "STOPWATCH":
            self.color = (200, 200, 100)
            self.value = 100  # per second
        elif self.type == "WINDMILL":
            self.color = (150, 200, 150)
            self.value = 400
        elif self.type == "CACTUS":
            self.color = DARK_GREEN
            self.value = 400
        elif self.type == "BRICK":
            self.color = BROWN
            self.value = 200
        elif self.type == "CHEESE":
            self.color = (255, 220, 50)
            self.value = 200
        # Holders
        elif self.type == "HUNGRY_MOUTH":
            self.color = (220, 100, 100)
            self.value = 1600
        elif self.type == "WHALE":
            self.color = (100, 150, 220)
            self.value = 800
            self.stored_balls = []
        elif self.type == "PIGGY_BANK":
            self.color = PINK
            self.value = 0
        # Spawners
        elif self.type == "CAMPFIRE":
            self.color = ORANGE
            self.value = 0
            self.charges = 3
        elif self.type == "FIRECRACKER":
            self.color = RED
            self.value = 100
            self.charges = 1
        elif self.type == "CHICKEN":
            self.color = (255, 200, 100)
            self.value = 0
            self.charges = 3  # Może stworzyć 3 jajka
        elif self.type == "GHOST_SPAWNER":
            self.color = (180, 180, 220)
            self.value = 0
            self.charges = 2
        # Limited
        elif self.type == "CANDLE":
            self.color = (255, 220, 150)
            self.value = 0
            self.is_lit = False
        # Multipliers
        elif self.type == "MULTIPLIER":
            self.color = NEON_PINK
            self.value = 0
        elif self.type == "RAINBOW":
            self.color = ORANGE
            self.value = 0
        elif self.type == "MEGA_BUMPER":
            self.color = PURPLE
            self.value = 150
            self.radius = PEG_RADIUS + 4
        elif self.type == "DIAMOND":
            self.color = (200, 230, 255)
            self.value = 200
        elif self.type == "GLUE":
            self.color = (200, 200, 150)
            self.value = 0
        elif self.type == "MUSEUM":
            self.color = (180, 160, 140)
            self.value = 0
        # Dangerous
        elif self.type == "BOMB":
            self.color = RED
            self.value = 500
        elif self.type == "SKULL":
            self.color = (50, 50, 50)
            self.value = -100
        elif self.type == "MAGNET":
            self.color = (150, 150, 150)
            self.value = 25
        # New Movers
        elif self.type == "NEST":
            self.color = (139, 90, 43)  # Brązowy
            self.value = 0
        elif self.type == "CAVE":
            self.color = (80, 80, 80)
            self.value = 0
        elif self.type == "BROOM":
            self.color = (150, 100, 50)
            self.value = 0
        # New Earners
        elif self.type == "PINBALL":
            self.color = (255, 100, 100)
            self.value = 200
        elif self.type == "BUBBLE":
            self.color = (200, 220, 255)
            self.value = 150
            self.charges = 1  # Znika po trafieniu
        elif self.type == "INVESTMENT":
            self.color = (0, 150, 0)
            self.value = 50  # Pasywne
        # New Holders
        elif self.type == "EGG_CARTON":
            self.color = (255, 250, 220)
            self.value = 0
            self.stored_balls = []  # Przechowuje max 12 jajek
        elif self.type == "CHEF_PAN":
            self.color = (100, 100, 100)
            self.value = 0
            self.stored_balls = []  # Przechowuje składniki
        # New Spawners
        elif self.type == "WATER_SPAWNER":
            self.color = (50, 100, 200)
            self.charges = 3
        elif self.type == "BOMB_GOBLIN":
            self.color = (100, 150, 50)  # Zielony goblin
            self.charges = 15  # HP
            self.value = 0
        # New Limited
        elif self.type == "REFRIGERATOR":
            self.color = (200, 220, 255)
            self.value = 0
        elif self.type == "JESTER":
            self.color = (255, 50, 150)
            self.charges = 5
        # Carriables
        elif self.type == "BREAD":
            self.color = (200, 150, 100)
            self.value = 0
        elif self.type == "TOMATO":
            self.color = (220, 50, 50)
            self.value = 0
        elif self.type == "EGGPLANT":
            self.color = (100, 50, 120)
            self.value = 0
        elif self.type == "TORCH":
            self.color = (255, 150, 50)
            self.value = 0
        elif self.type == "SWORD":
            self.color = (180, 180, 200)
            self.value = 0
        elif self.type == "MAP":
            self.color = (220, 200, 150)
            self.value = 0
        elif self.type == "HAT":
            self.color = (50, 50, 50)
            self.value = 0
        elif self.type == "CAMERA":
            self.color = (60, 60, 60)
            self.value = 0
            
    def update(self):
        if self.hit_flash > 0:
            self.hit_flash -= 10
        if self.cooldown > 0:
            self.cooldown -= 1
            
    def get_description(self):
        return BLOCK_DESCRIPTIONS.get(self.type, f"{self.type}: Standardowy kołek")
    
    def draw(self, surface, hovered=False):
        # Glow przy hover
        if hovered:
            glow_surf = pygame.Surface((50, 50), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*WHITE[:3], 50), (25, 25), 20)
            surface.blit(glow_surf, (int(self.pos.x) - 25, int(self.pos.y) - 25))
        
        # Pulse effect when hit - glowing ring
        if self.hit_flash > 0:
            pulse_ratio = self.hit_flash / 100
            pulse_size = int(self.radius + 8 * pulse_ratio)
            pulse_alpha = int(150 * pulse_ratio)
            pulse_surf = pygame.Surface((pulse_size * 3, pulse_size * 3), pygame.SRCALPHA)
            pygame.draw.circle(pulse_surf, (*self.color[:3], pulse_alpha), 
                             (pulse_size * 3 // 2, pulse_size * 3 // 2), pulse_size)
            surface.blit(pulse_surf, (int(self.pos.x) - pulse_size * 3 // 2, 
                                      int(self.pos.y) - pulse_size * 3 // 2))
        
        # Flash effect
        color = self.color
        draw_radius = self.radius
        if self.hit_flash > 0:
            flash_ratio = self.hit_flash / 100
            color = (
                min(255, self.color[0] + int(100 * flash_ratio)),
                min(255, self.color[1] + int(100 * flash_ratio)),
                min(255, self.color[2] + int(100 * flash_ratio))
            )
            # Pulsowanie rozmiaru
            draw_radius = int(self.radius + 3 * flash_ratio)
        
        # Rysowanie
        if self.type != "NORMAL" and self.type in PEG_TEXTURES:
            # Użyj tekstury z assets
            texture = PEG_TEXTURES[self.type]
            # Skaluj jeśli pulsuje
            if draw_radius != self.radius:
                scale_factor = draw_radius / self.radius
                new_size = int(TEXTURE_SIZE * scale_factor)
                texture = pygame.transform.smoothscale(PEG_TEXTURES[self.type], (new_size, new_size))
            # Rysuj teksturę wycentrowaną
            tex_x = int(self.pos.x) - texture.get_width() // 2
            tex_y = int(self.pos.y) - texture.get_height() // 2
            surface.blit(texture, (tex_x, tex_y))
        else:
            # Fallback: kolorowe kółko dla normalnych pegów lub brakujących tekstur
            pygame.draw.circle(surface, color, (int(self.pos.x), int(self.pos.y)), draw_radius)
            # Obramówka dla lepszej widoczności
            pygame.draw.circle(surface, WHITE, (int(self.pos.x), int(self.pos.y)), draw_radius, 2)
            
            # Jeśli special peg bez tekstury - pokaż tekst
            if self.type != "NORMAL" and self.type in PEG_ICONS:
                icon_text = PEG_ICONS[self.type]
                icon_font = pygame.font.SysFont("Arial", 10 if len(icon_text) > 2 else 12, bold=True)
                text_surf = icon_font.render(icon_text, True, WHITE)
                text_x = int(self.pos.x) - text_surf.get_width() // 2
                text_y = int(self.pos.y) - text_surf.get_height() // 2
                surface.blit(text_surf, (text_x, text_y))
            
    def check_collision(self, ball, all_pegs):
        dist = self.pos.distance_to(ball.pos)
        if dist < self.radius + ball.radius:
            # Odbicie
            if dist > 0:
                normal = (ball.pos - self.pos).normalize()
            else:
                normal = pygame.math.Vector2(0, -1)
            
            ball.vel = ball.vel.reflect(normal) * BOUNCINESS
            overlap = (self.radius + ball.radius) - dist
            ball.pos += normal * overlap
            
            self.hit_flash = 100
            ball.glow = 80
            
            # Jeśli special peg ma cooldown, tylko odbij bez efektów
            if self.type != "NORMAL" and self.cooldown > 0:
                return 0, False, None
            
            earned = 0
            destroy_ball = False
            
            # Logika specjalna - nowa zwraca też spawn_ball
            spawn_ball = None
            self.was_hit_this_round = True
            
            # Ustaw bazowy cooldown dla special pegs (30 klatek = 0.5s)
            if self.type != "NORMAL":
                self.cooldown = 30
            
            # === MOVERS ===
            if self.type == "JUMP_ROPE":
                ball.vel.y = -abs(ball.vel.y) - 5  # Mocne odbicie do góry
                
            elif self.type == "MUSHROOM":
                if self.cooldown <= 0:
                    ball.vel.y = -abs(ball.vel.y) - 4
                    earned = 50
                    self.cooldown = 60  # 1 sekunda cooldown
                    
            elif self.type == "PARACHUTE":
                if ball.pos.y > SCREEN_HEIGHT - 200:  # Blisko dna
                    ball.ball_type = "GHOST"  # Odwraca grawitację
                    
            # === EARNERS ===
            elif self.type == "TREE":
                if ball.vel.y < 0 and ball.pos.y > self.pos.y:
                    remaining = MAX_TREE_EARNINGS - self.total_earned
                    age_bonus = self.age * 20
                    base_value = self.value + age_bonus
                    if remaining > 0:
                        earned = min(base_value, remaining)
                        self.total_earned += earned
                        
            elif self.type == "ANCHOR":
                earned = self.value  # $800
                
            elif self.type == "STOPWATCH":
                earned = self.value  # Podstawa
                
            elif self.type == "WINDMILL":
                earned = self.value  # $400
                
            elif self.type == "CACTUS":
                destroy_ball = True  # Niszczy piłkę
                
            elif self.type == "BRICK":
                earned = self.value  # $200
                spawn_ball = Ball(self.pos.x, self.pos.y + 20, "COIN")
                
            elif self.type == "CHEESE":
                age_bonus = self.age * 20
                earned = self.value + age_bonus
                
            # === HOLDERS ===
            elif self.type == "HUNGRY_MOUTH":
                food_count = len([c for c in ball.carrying if c in ["BREAD", "TOMATO", "CHEESE"]])
                if food_count > 0:
                    earned = self.value * food_count
                    ball.carrying = [c for c in ball.carrying if c not in ["BREAD", "TOMATO", "CHEESE"]]
                    
            elif self.type == "WHALE":
                if len(self.stored_balls) < 3:
                    self.stored_balls.append(1)
                else:
                    earned = self.value * len(self.stored_balls)
                    self.stored_balls = []
                    
            elif self.type == "PIGGY_BANK":
                if ball.ball_type == "COIN":
                    earned = 200
                    
            # === SPAWNERS ===
            elif self.type == "CAMPFIRE":
                if self.charges > 0:
                    self.charges -= 1
                    spawn_ball = Ball(self.pos.x, self.pos.y - 20, "FIREBALL")
                    
            elif self.type == "FIRECRACKER":
                if self.charges > 0:
                    self.charges -= 1
                    earned = 100
                    # Spawnuje wiele fireballi
                    spawn_ball = Ball(self.pos.x, self.pos.y - 20, "FIREBALL")
                    
            elif self.type == "GHOST_SPAWNER":
                if self.charges > 0:
                    self.charges -= 1
                    spawn_ball = Ball(self.pos.x, self.pos.y - 20, "GHOST")
                    
            # === LIMITED ===
            elif self.type == "CANDLE":
                if ball.ball_type == "FIREBALL" or "TORCH" in ball.carrying:
                    self.is_lit = True
                    
            # === MULTIPLIERS ===
            elif self.type == "MULTIPLIER":
                ball.multiplier *= 2
                
            elif self.type == "RAINBOW":
                earned = random.choice([50, 100, 150, 200, 250, 300])
                
            elif self.type == "GLUE":
                ball.multiplier *= 1.1
                
            # === DANGEROUS ===
            elif self.type == "BOMB":
                earned = self.value
                destroy_ball = True
                
            elif self.type == "MAGNET":
                ball.vel.y += 2
                earned = self.value
                
            # === TELEPORTER ===
            elif self.type == "TELEPORTER":
                targets = [p for p in all_pegs if p.type == "TELEPORTER" and p != self]
                if targets:
                    target = random.choice(targets)
                    ball.pos = pygame.math.Vector2(target.pos.x, target.pos.y + 20)
                    
            # === CARRIABLES ===
            elif self.type in ["BREAD", "TOMATO", "EGGPLANT"]:
                ball.carrying.append(self.type)
                
            elif self.type == "TORCH":
                ball.carrying.append(self.type)
                ball.ball_type = "FIREBALL"
                
            elif self.type == "SWORD":
                ball.carrying.append(self.type)
                earned = 3  # Bonus damage
                
            elif self.type == "MAP":
                ball.carrying.append(self.type)
                if random.random() < 0.2:  # 20% szans na tajemnicę
                    earned = random.randint(100, 500)
                    
            elif self.type == "HAT":
                ball.carrying.append(self.type)
                # Podwójne Coin Ball - obsłużone przy BRICK
                
            elif self.type == "CAMERA":
                ball.carrying.append(self.type)
                
            # === NEW MOVERS ===
            elif self.type == "NEST":
                ball.vel.y = -abs(ball.vel.y) - 4  # Jak Jump Rope
                if ball.ball_type == "EGG":
                    earned = 100  # Bonus za jajka
                    
            elif self.type == "CAVE":
                # Tunel - przenosi pilkę niżej
                ball.pos.y += 50
                ball.vel.x *= 0.5
                
            elif self.type == "BROOM":
                # Pilka leci prosto
                ball.vel.x = 0
                ball.vel.y = abs(ball.vel.y) + 3
                
            # === NEW EARNERS ===
            elif self.type == "PINBALL":
                earned = self.value  # $200
                ball.vel = ball.vel.normalize() * 8  # Mocne odbicie
                
            elif self.type == "BUBBLE":
                if self.charges > 0:
                    earned = self.value  # $150
                    self.charges -= 1
                    if self.charges <= 0:
                        self.type = "NORMAL"  # Znika
                        self.setup_type()
                        
            elif self.type == "INVESTMENT":
                self.charges += 1  # Akumuluje
                earned = self.value * self.charges  # Rośnie
                
            # === NEW HOLDERS ===
            elif self.type == "EGG_CARTON":
                if ball.ball_type == "EGG":
                    if len(self.stored_balls) < 12:
                        self.stored_balls.append(ball)
                        ball.active = False
                        # Gdy pełne = 8x bonus dla sąsiadów (obsłużone w Candle mult)
                        
            elif self.type == "CHEF_PAN":
                food_items = ["BREAD", "TOMATO", "EGGPLANT", "CHEESE"]
                for item in ball.carrying:
                    if item in food_items:
                        self.stored_balls.append(item)
                        ball.carrying.remove(item)
                        earned = 200  # Bonus za składnik
                        break
                        
            # === NEW SPAWNERS ===
            elif self.type == "CHICKEN":
                if self.charges > 0:
                    self.charges -= 1
                    spawn_ball = Ball(self.pos.x, self.pos.y - 20, "EGG")
                    
            elif self.type == "WATER_SPAWNER":
                if self.charges > 0:
                    self.charges -= 1
                    spawn_ball = Ball(self.pos.x, self.pos.y - 20, "WATER")
                    
            elif self.type == "BOMB_GOBLIN":
                # Ma HP, gdy zniszczony wyrzuca Fireballe
                self.charges -= 1
                if self.charges <= 0:
                    spawn_ball = Ball(self.pos.x, self.pos.y - 20, "FIREBALL")
                    earned = 500
                    self.type = "NORMAL"
                    self.setup_type()
                    
            # === NEW LIMITED ===
            elif self.type == "REFRIGERATOR":
                # Resetuje cooldown sąsiadów
                for peg in all_pegs:
                    if self.pos.distance_to(peg.pos) < PEG_SPACING_X * 1.5:
                        peg.cooldown = 0
                        
            elif self.type == "JESTER":
                if self.charges > 0:
                    self.charges -= 1
                    earned = 50 * (5 - self.charges)  # Więcej im mniej ładunków
                    
            elif self.type == "MUSEUM":
                earned = 0  # Buff dla sąsiadów - dodany do candle_mult
                    
            else:
                earned = self.value
            
            # Mnożnik od sąsiedniej Candle i Egg Carton
            candle_mult = 1
            for peg in all_pegs:
                if peg.type == "CANDLE" and peg.is_lit:
                    if self.pos.distance_to(peg.pos) < PEG_SPACING_X * 1.5:
                        candle_mult *= 2
                # Egg Carton pełne = 8x
                if peg.type == "EGG_CARTON" and len(peg.stored_balls) >= 12:
                    if self.pos.distance_to(peg.pos) < PEG_SPACING_X * 1.5:
                        candle_mult *= 8
                # Museum buff
                if peg.type == "MUSEUM":
                    if self.pos.distance_to(peg.pos) < PEG_SPACING_X * 1.5:
                        candle_mult *= 1.5
            
            # Zastosuj mnożniki
            if earned > 0:
                earned = int(earned * ball.multiplier * candle_mult)
                ball.multiplier = 1
            elif earned < 0:
                earned = int(earned * candle_mult)
                
            return earned, destroy_ball, spawn_ball
        return 0, False, None


# --- KLASA DŹWIGNI ---
class Lever:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 80
        self.height = 30
        self.handle_y = 0
        self.pulled = False
        self.pull_progress = 0
        self.released = False
        
    def update(self, mouse_pressed, mouse_pos):
        handle_rect = pygame.Rect(self.x - 20, self.y + self.handle_y, 40, 50)
        
        if mouse_pressed and handle_rect.collidepoint(mouse_pos):
            self.pulled = True
            
        if self.pulled and mouse_pressed:
            target_y = min(60, max(0, mouse_pos[1] - self.y))
            self.handle_y = target_y
            self.pull_progress = self.handle_y / 60
        elif self.pulled and not mouse_pressed:
            if self.pull_progress > 0.7:
                self.released = True
            self.pulled = False
            self.handle_y = 0
            self.pull_progress = 0
            
    def draw(self, surface):
        # Podstawa
        pygame.draw.rect(surface, GRAY, (self.x - 25, self.y - 10, 50, 80), border_radius=5)
        
        # Szczelina
        pygame.draw.rect(surface, BLACK, (self.x - 5, self.y, 10, 60))
        
        # Uchwyt
        handle_color = NEON_GREEN if self.pull_progress > 0.7 else RED
        pygame.draw.circle(surface, handle_color, (self.x, self.y + int(self.handle_y) + 15), 18)
        pygame.draw.circle(surface, WHITE, (self.x, self.y + int(self.handle_y) + 15), 18, 3)
        
        # Tekst
        text = small_font.render("PULL!", True, WHITE)
        surface.blit(text, (self.x - text.get_width()//2, self.y + 75))


# --- KLASA SLOTU ---
class Slot:
    def __init__(self, x, y, value, index):
        self.rect = pygame.Rect(x, y, SLOT_WIDTH, SLOT_HEIGHT)
        self.value = value
        self.index = index
        self.flash = 0
        self.balls_caught = 0
        
    def update(self):
        if self.flash > 0:
            self.flash -= 5
            
    def check_ball(self, ball):
        if ball.active and ball.pos.y > self.rect.top:
            if self.rect.left < ball.pos.x < self.rect.right:
                ball.active = False
                self.flash = 100
                self.balls_caught += 1
                return self.value * ball.multiplier
        return 0
    
    def draw(self, surface):
        # Kolor bazowany na wartości (zaktualizowane dla 10-50)
        if self.value >= 50:
            color = GOLD
        elif self.value >= 40:
            color = ORANGE
        elif self.value >= 30:
            color = PURPLE
        elif self.value >= 20:
            color = BLUE
        else:
            color = GRAY
            
        # Flash
        if self.flash > 0:
            flash_color = (
                min(255, color[0] + self.flash),
                min(255, color[1] + self.flash),
                min(255, color[2] + self.flash)
            )
            color = flash_color
            
        pygame.draw.rect(surface, color, self.rect, border_radius=5)
        pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=5)
        
        # Wartość
        text = font.render(f"${self.value}", True, WHITE)
        surface.blit(text, (self.rect.centerx - text.get_width()//2, 
                           self.rect.centery - text.get_height()//2))


# --- POJEMNIK NA KULKI ---
class BallContainer:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 120
        self.height = 60
        self.balls_inside = BALLS_PER_ROUND
        self.open = False
        self.open_progress = 0
        
    def release(self):
        self.open = True
        
    def update(self):
        if self.open and self.open_progress < 1:
            self.open_progress += 0.1
            
    def draw(self, surface):
        # Pojemnik
        pygame.draw.rect(surface, DARK_GRAY, 
                        (self.x - self.width//2, self.y, self.width, self.height),
                        border_radius=10)
        
        # Kulki wewnątrz (wizualizacja) - BEZ losowego trzęsienia
        for i in range(self.balls_inside):
            bx = self.x - 40 + (i % 3) * 25
            by = self.y + 15 + (i // 3) * 20
            pygame.draw.circle(surface, GOLD, (bx, by), 8)
        
        # Klapka (dno)
        if not self.open:
            pygame.draw.rect(surface, (100, 100, 100), 
                           (self.x - self.width//2 + 10, self.y + self.height - 5, 
                            self.width - 20, 10))
        else:
            # Otwarta klapka
            offset = int(self.open_progress * 50)
            pygame.draw.rect(surface, (100, 100, 100), 
                           (self.x - self.width//2 + 10 + offset, self.y + self.height - 5, 
                            self.width - 20, 10))


# --- SYSTEM REROLL ---
class RerollSystem:
    def __init__(self):
        # Wszystkie dostępne triggery pogrupowane z cenami (tier)
        # Tier 1 (tanie): $50
        self.tier1 = ["BUMPER", "TREE", "MUSHROOM", "BREAD", "TOMATO", "EGGPLANT", "NEST"]
        # Tier 2 (srednie): $150
        self.tier2 = ["JUMP_ROPE", "TELEPORTER", "STOPWATCH", "BRICK", "CHEESE", "MAGNET", "PINBALL", "BUBBLE", "CAVE"]
        # Tier 3 (drogie): $300
        self.tier3 = ["ANCHOR", "WINDMILL", "MULTIPLIER", "RAINBOW", "TORCH", "PIGGY_BANK", "INVESTMENT", "SWORD", "MAP", "MUSEUM"]
        # Tier 4 (bardzo drogie): $500
        self.tier4 = ["MEGA_BUMPER", "DIAMOND", "CAMPFIRE", "HUNGRY_MOUTH", "WHALE", "CANDLE", "EGG_CARTON", "CHEF_PAN", "HAT", "CHICKEN"]
        # Tier 5 (legendarne): $800
        self.tier5 = ["FIRECRACKER", "GHOST_SPAWNER", "GLUE", "PARACHUTE", "WATER_SPAWNER", "BOMB_GOBLIN", "REFRIGERATOR", "JESTER"]
        # Niebezpieczne (darmowe)
        self.dangerous = ["BOMB", "SKULL", "CACTUS"]
        
        # Ceny za tier
        self.tier_prices = {
            1: 50, 2: 150, 3: 300, 4: 500, 5: 800
        }
        
        self.available_types = self.tier1 + self.tier2 + self.tier3 + self.tier4 + self.tier5
        self.dangerous_types = self.dangerous
        self.current_options = []
        self.base_reroll_cost = 50
        self.reroll_cost = 50
        self.reroll_count = 0  # Ile razy rerollowano
        self.generate_options()
    
    def get_tier(self, trigger_type):
        if trigger_type in self.tier1: return 1
        if trigger_type in self.tier2: return 2
        if trigger_type in self.tier3: return 3
        if trigger_type in self.tier4: return 4
        if trigger_type in self.tier5: return 5
        if trigger_type in self.dangerous: return 0  # Darmowe
        return 1
    
    def get_price(self, trigger_type, current_round=1):
        tier = self.get_tier(trigger_type)
        if tier == 0:
            return 0  # Dangerous sa darmowe
        base_price = self.tier_prices.get(tier, 50)
        # Cena rosnie z runda (+20% za runde)
        round_multiplier = 1 + (current_round - 1) * 0.2
        return int(base_price * round_multiplier)
        
    def generate_options(self):
        # 3 opcje z roznych tierow
        all_pool = self.available_types.copy()
        self.current_options = random.sample(all_pool, min(3, len(all_pool)))
        # 20% szans na dangerous
        if random.random() < 0.2:
            self.current_options[random.randint(0, 2)] = random.choice(self.dangerous_types)
        
    def reroll(self):
        self.reroll_count += 1
        self.reroll_cost = self.base_reroll_cost + self.reroll_count * 25  # +$25 za kazdy reroll
        self.generate_options()


# --- GŁÓWNA GRA ---
def main():
    running = True
    
    # Stan gry
    game_state = "MENU"  # MENU, PLAYING, SHOP, BALL_SHOP, ROUND_END, QUOTA_CHECK, GAME_OVER, VICTORY, REMOVING, PLACING
    money = 0
    current_round = 1
    quota = 500  # Pierwsza kwota do osiągnięcia
    round_money = 0
    balls_left = BALLS_PER_ROUND  # Ile kulek zostało w rundzie
    
    # Timer
    timer_running = False
    time_left = ROUND_TIME
    last_tick = 0
    
    # Obiekty
    balls = []
    pegs = []
    slots = []
    
    # Dźwignia i pojemnik
    lever = Lever(SCREEN_WIDTH - 80, 200)
    ball_container = BallContainer(SCREEN_WIDTH // 2, 80)
    
    # Reroll
    reroll_system = RerollSystem()
    selected_peg_type = None
    placing_mode = False
    editing_peg = None  # Peg being moved in EDITING mode
    
    # Hover info
    hovered_peg = None
    
    # Efekty
    screen_shake = 0
    combo = 0
    combo_timer = 0
    floating_texts = []  # [(text, x, y, timer, color)]
    
    # Generuj podstawową piramidę kołków z losowymi ulepszeniami na start
    def generate_pyramid():
        pegs.clear()
        # Centrum gry
        center_x = SCREEN_WIDTH // 2
        starting_types = ["BUMPER", "TREE", "DIAMOND", "MULTIPLIER", "RAINBOW"]
        
        for row in range(PYRAMID_ROWS):
            pegs_in_row = row + 3
            row_width = (pegs_in_row - 1) * PEG_SPACING_X
            start_x = center_x - row_width // 2
            y = PYRAMID_START_Y + row * PEG_SPACING_Y
            
            for col in range(pegs_in_row):
                x = start_x + col * PEG_SPACING_X
                
                # Losowe ulepszenia w środkowych rzędach (3-8) i środkowych kolumnach
                peg_type = "NORMAL"
                if 3 <= row <= 8:
                    # Większa szansa na ulepszenie w środku
                    center_col = pegs_in_row // 2
                    if abs(col - center_col) <= 2 and random.random() < 0.15:
                        peg_type = random.choice(starting_types)
                
                pegs.append(Peg(x, y, peg_type))
    
    def generate_slots():
        slots.clear()
        total_width = SLOT_COUNT * SLOT_WIDTH
        # Centrum gry
        center_x = SCREEN_WIDTH // 2
        start_x = center_x - total_width // 2
        y = SCREEN_HEIGHT - SLOT_HEIGHT - 20
        
        for i in range(SLOT_COUNT):
            slots.append(Slot(start_x + i * SLOT_WIDTH, y, SLOT_VALUES[i], i))
    
    def spawn_one_ball():
        """Spawnuj jedną kulkę"""
        # Centrum gry
        center_x = SCREEN_WIDTH // 2
        ball = Ball(center_x + random.randint(-20, 20), 150)
        ball.vel.y = 2 + random.random()
        balls.append(ball)
    
    def add_floating_text(text, x, y, color=GOLD):
        floating_texts.append([text, x, y, 60, color])
    
    def reset_round():
        nonlocal timer_running, time_left, round_money, combo, balls, balls_left
        timer_running = False
        time_left = ROUND_TIME
        round_money = 0
        combo = 0
        balls = []  # Czyść kulki
        balls_left = BALLS_PER_ROUND  # Reset liczby kulek
        ball_container.balls_inside = BALLS_PER_ROUND
        ball_container.open = False
        ball_container.open_progress = 0
        lever.released = False
        lever.pulled = False
        # Reset drzew
        for peg in pegs:
            if peg.type == "TREE":
                peg.total_earned = 0
    
    def next_round():
        nonlocal current_round, game_state, quota
        current_round += 1
        
        # Co 5 rund sprawdź limit
        if current_round % QUOTA_INTERVAL == 1 and current_round > 1:
            game_state = "QUOTA_CHECK"
        else:
            game_state = "SHOP"
            reroll_system.generate_options()
            
        reset_round()
        
        # Zwiększ limit co 5 rund
        if current_round % QUOTA_INTERVAL == 0:
            quota = int(quota * 2.5)
    
    generate_pyramid()
    generate_slots()
    
    while running:
        dt = clock.tick(FPS) / 1000.0
        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()[0]
        
        # Screen shake
        shake_offset = (0, 0)
        if screen_shake > 0:
            shake_offset = (random.randint(-3, 3), random.randint(-3, 3))
            screen_shake -= 1
        
        screen.fill(BLACK)
        
        # --- EVENTS ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if game_state in ["GAME_OVER", "VICTORY"]:
                        # Restart
                        money = 0
                        current_round = 1
                        quota = 500
                        generate_pyramid()
                        generate_slots()
                        reset_round()
                        game_state = "MENU"
                    elif game_state == "MENU":
                        running = False
                        
                if event.key == pygame.K_SPACE:
                    if game_state == "MENU":
                        game_state = "PLAYING"
                        reset_round()
                        
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Obsługa modyfikatorów w MENU
                if game_state == "MENU":
                    btn_width = 180
                    btn_height = 35
                    btn_spacing = 10
                    start_y = 380
                    
                    for i, (key, mod) in enumerate(GAME_MODIFIERS.items()):
                        col = i % 2
                        row = i // 2
                        btn_x = SCREEN_WIDTH//2 - btn_width - btn_spacing//2 + col * (btn_width + btn_spacing)
                        btn_y = start_y + row * (btn_height + btn_spacing)
                        
                        btn_rect = pygame.Rect(btn_x, btn_y, btn_width, btn_height)
                        if btn_rect.collidepoint(mouse_pos):
                            GAME_MODIFIERS[key]["active"] = not GAME_MODIFIERS[key]["active"]
                
                elif game_state == "SHOP":
                    # Wybór bloku - dopasowane pozycje
                    option_width = 150
                    option_spacing = 20
                    total_options_width = 3 * option_width + 2 * option_spacing
                    start_x = (SCREEN_WIDTH - total_options_width) // 2
                    
                    for i, opt in enumerate(reroll_system.current_options):
                        rect = pygame.Rect(start_x + i * (option_width + option_spacing), 665, option_width, 55)
                        if rect.collidepoint(mouse_pos):
                            selected_peg_type = opt
                            placing_mode = True
                            game_state = "PLACING"
                            
                    # Reroll button - nowa pozycja
                    reroll_rect = pygame.Rect(SCREEN_WIDTH - 130, 665, 100, 35)
                    if reroll_rect.collidepoint(mouse_pos) and money >= reroll_system.reroll_cost:
                        money -= reroll_system.reroll_cost
                        reroll_system.reroll()
                        
                    # Skip button - nowa pozycja
                    skip_rect = pygame.Rect(SCREEN_WIDTH - 130, 710, 100, 35)
                    if skip_rect.collidepoint(mouse_pos):
                        game_state = "PLAYING"
                    
                    # Remove button - usuń przedmiot
                    remove_rect = pygame.Rect(30, 665, 100, 55)
                    if remove_rect.collidepoint(mouse_pos):
                        game_state = "REMOVING"
                        
                elif game_state == "PLACING":
                    # Postaw blok na kołku
                    for peg in pegs:
                        if peg.pos.distance_to(pygame.math.Vector2(mouse_pos)) < 25:
                            if peg.type == "NORMAL":
                                peg.type = selected_peg_type
                                peg.setup_type()
                                game_state = "PLAYING"
                                placing_mode = False
                                break
                    
                    # Prawy przycisk - anuluj
                    if event.button == 3:
                        game_state = "SHOP"
                        placing_mode = False
                
                elif game_state == "REMOVING":
                    # Usuń blok z kołka
                    for peg in pegs:
                        if peg.pos.distance_to(pygame.math.Vector2(mouse_pos)) < 25:
                            if peg.type != "NORMAL":
                                peg.type = "NORMAL"
                                peg.setup_type()
                                game_state = "SHOP"
                                break
                    
                    # Prawy przycisk - anuluj
                    if event.button == 3:
                        game_state = "SHOP"
                        
                elif game_state == "QUOTA_CHECK":
                    if money >= quota:
                        game_state = "SHOP"
                        reroll_system.generate_options()
                    else:
                        game_state = "GAME_OVER"
                
                elif game_state == "BALL_SHOP":
                    # Sklep po każdej kulce - z cenami!
                    option_width = 150
                    option_spacing = 20
                    total_options_width = 3 * option_width + 2 * option_spacing
                    start_x = (SCREEN_WIDTH - total_options_width) // 2
                    
                    for i, opt in enumerate(reroll_system.current_options):
                        rect = pygame.Rect(start_x + i * (option_width + option_spacing), 665, option_width, 55)
                        if rect.collidepoint(mouse_pos):
                            price = reroll_system.get_price(opt, current_round)
                            if money >= price:
                                money -= price
                                selected_peg_type = opt
                                placing_mode = True
                                game_state = "PLACING"
                    
                    # Reroll
                    reroll_rect = pygame.Rect(SCREEN_WIDTH - 130, 665, 100, 35)
                    if reroll_rect.collidepoint(mouse_pos) and money >= reroll_system.reroll_cost:
                        money -= reroll_system.reroll_cost
                        reroll_system.reroll()
                    
                    # Skip (kontynuuj grę)
                    skip_rect = pygame.Rect(SCREEN_WIDTH - 130, 710, 100, 35)
                    if skip_rect.collidepoint(mouse_pos):
                        game_state = "PLAYING"
                    
                    # EDIT button
                    edit_rect = pygame.Rect(30, 665, 80, 35)
                    if edit_rect.collidepoint(mouse_pos):
                        game_state = "EDITING"
                        editing_peg = None
                    
                    # REMOVE button
                    remove_rect = pygame.Rect(30, 710, 80, 35)
                    if remove_rect.collidepoint(mouse_pos):
                        game_state = "REMOVING"
                
                elif game_state == "EDITING":
                    # Tryb edycji - przenoś ulepszenia
                    cancel_rect = pygame.Rect(SCREEN_WIDTH//2 - 60, 665, 120, 30)
                    if cancel_rect.collidepoint(mouse_pos):
                        game_state = "BALL_SHOP"
                        editing_peg = None
                    else:
                        for peg in pegs:
                            if peg.pos.distance_to(pygame.math.Vector2(mouse_pos)) < 25:
                                if editing_peg is None:
                                    # Wybierz peg do przeniesienia
                                    if peg.type != "NORMAL":
                                        editing_peg = peg
                                else:
                                    # Przenieś na nowy peg
                                    if peg.type == "NORMAL":
                                        peg.type = editing_peg.type
                                        peg.setup_type()
                                        editing_peg.type = "NORMAL"
                                        editing_peg.setup_type()
                                        editing_peg = None
                                break
                    
                    # Prawy przycisk - anuluj wybór
                    if event.button == 3:
                        if editing_peg:
                            editing_peg = None
                        else:
                            game_state = "BALL_SHOP"
                        
                elif game_state == "ROUND_END":
                    next_round()
        
        # --- UPDATE ---
        
        # Timer
        if timer_running and time_left > 0:
            time_left -= dt
            if time_left <= 0:
                time_left = 0
                # Koniec rundy
                money += round_money
                game_state = "ROUND_END"
        
        # Floating texts
        for ft in floating_texts[:]:
            ft[2] -= 1  # Move up
            ft[3] -= 1  # Timer
            if ft[3] <= 0:
                floating_texts.remove(ft)
        
        # Combo timer
        if combo_timer > 0:
            combo_timer -= 1
        else:
            combo = 0
        
        if game_state == "PLAYING":
            # Dźwignia
            lever.update(mouse_pressed, mouse_pos)
            
            # Jeśli dźwignia pociągnięta i są jeszcze kulki
            if lever.released and balls_left > 0:
                # Sprawdź czy poprzednia kulka spadła
                active_ball_exists = any(b.active for b in balls)
                if not active_ball_exists:
                    # Start timera przy pierwszej kulce
                    if not timer_running:
                        timer_running = True
                        last_tick = time.time()
                    
                    # Spawnuj jedną kulkę
                    spawn_one_ball()
                    balls_left -= 1
                    ball_container.balls_inside = balls_left
                    ball_container.release()
                    
                lever.released = False
            
            # Pojemnik
            ball_container.update()
            
            # Kulki
            active_balls = False
            for ball in balls:
                if ball.active:
                    active_balls = True
                    ball.update()
                    
                    # Kolizje z kołkami
                    for peg in pegs:
                        earned, destroy, spawn_ball = peg.check_collision(ball, pegs)
                        if earned != 0:
                            round_money += earned
                            combo += 1
                            combo_timer = 60
                            
                            # Efekty
                            color = NEON_GREEN if earned > 0 else RED
                            add_floating_text(f"+${earned}" if earned > 0 else f"${earned}", 
                                            ball.pos.x, ball.pos.y - 20, color)
                            screen_shake = 3
                        
                        # Spawn nowej piłki (np. z Campfire, Brick)
                        if spawn_ball is not None:
                            balls.append(spawn_ball)
                            add_floating_text(f"NEW {spawn_ball.ball_type}!", spawn_ball.pos.x, spawn_ball.pos.y - 20, CYAN)
                            
                        if destroy:
                            ball.active = False
                            add_floating_text("BOOM!", ball.pos.x, ball.pos.y, RED)
                            screen_shake = 10
                    
                    # Sloty na dole - małe bonusy
                    for slot in slots:
                        earned = slot.check_ball(ball)
                        if earned > 0:
                            round_money += earned
                            add_floating_text(f"+${earned}", slot.rect.centerx, slot.rect.top - 20, GOLD)
                    
                    # Dezaktywuj kulkę gdy spadnie poniżej ekranu
                    if ball.pos.y > SCREEN_HEIGHT - 50:
                        ball.active = False
                        # Po każdej kulce pokaż sklep (jeśli zostały jeszcze kulki lub to ostatnia)
                        money += round_money  # Dodaj zarobki od razu
                        round_money = 0
                        reroll_system.generate_options()
                        if balls_left > 0:
                            game_state = "BALL_SHOP"
            
            # Sprawdź koniec rundy - wszystkie kulki zużyte i żadna nie jest aktywna
            if timer_running and balls_left == 0 and not active_balls and len(balls) > 0:
                game_state = "ROUND_END"
        
        # Update pegs
        for peg in pegs:
            peg.update()
            
        # Update slots
        for slot in slots:
            slot.update()
        
        # --- HOVER DETECTION ---
        hovered_peg = None
        for peg in pegs:
            if peg.pos.distance_to(pygame.math.Vector2(mouse_pos)) < peg.radius + 5:
                hovered_peg = peg
                break
        
        # --- DRAWING ---
        
        # Tło z gradientem
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            color = (int(10 + ratio * 20), int(10 + ratio * 15), int(20 + ratio * 30))
            pygame.draw.line(screen, color, 
                           (shake_offset[0], y + shake_offset[1]), 
                           (SCREEN_WIDTH + shake_offset[0], y + shake_offset[1]))
        
        # === PRZYCISKI MODYFIKATORÓW (górny prawy róg) ===
        mod_x = SCREEN_WIDTH - 150
        mod_y = 10
        active_mods = sum(1 for m in GAME_MODIFIERS.values() if m["active"])
        if active_mods > 0:
            mod_text = small_font.render(f"Modyfikatory: {active_mods}", True, RED)
        else:
            mod_text = small_font.render("Modyfikatory: 0", True, GRAY)
        screen.blit(mod_text, (mod_x, mod_y))
        
        # Lista aktywnych modyfikatorów
        mod_y += 18
        for key, mod in GAME_MODIFIERS.items():
            if mod["active"]:
                mod_label = small_font.render(f"- {mod['name']}", True, RED)
                screen.blit(mod_label, (mod_x, mod_y))
                mod_y += 14
        
        # === ŚCIANY PIRAMIDY ===
        game_center = SCREEN_WIDTH // 2
        top_left = game_center - 80
        top_right = game_center + 80
        bottom_left = game_center - (PYRAMID_ROWS * PEG_SPACING_X) // 2 - 40
        bottom_right = game_center + (PYRAMID_ROWS * PEG_SPACING_X) // 2 + 40
        wall_top = PYRAMID_START_Y - 50
        wall_bottom = SCREEN_HEIGHT - SLOT_HEIGHT - 30
        
        pygame.draw.line(screen, (60, 60, 80), 
                        (top_left, wall_top), 
                        (bottom_left, wall_bottom), 4)
        pygame.draw.line(screen, (60, 60, 80), 
                        (top_right, wall_top), 
                        (bottom_right, wall_bottom), 4)
        
        # Kołki
        for peg in pegs:
            peg.draw(screen, peg == hovered_peg)
        
        # Sloty
        for slot in slots:
            slot.draw(screen)
        
        # Kulki
        for ball in balls:
            ball.draw(screen)
        
        # Pojemnik i dźwignia (tylko w PLAYING)
        if game_state in ["PLAYING", "MENU"]:
            ball_container.draw(screen)
            lever.draw(screen)
        
        # Floating texts
        for text, x, y, timer, color in floating_texts:
            alpha = min(255, timer * 4)
            text_surf = font.render(text, True, color)
            text_surf.set_alpha(alpha)
            screen.blit(text_surf, (x - text_surf.get_width()//2, y))
        
        # --- UI ---
        
        # Górny panel
        pygame.draw.rect(screen, (20, 20, 30, 200), (0, 0, SCREEN_WIDTH, 70))
        
        # Pieniądze
        money_text = big_font.render(f"${money:,}", True, GOLD)
        screen.blit(money_text, (20, 15))
        
        # Runda
        round_text = font.render(f"Runda {current_round}", True, WHITE)
        screen.blit(round_text, (20, 50))
        
        # Timer
        if timer_running or game_state == "PLAYING":
            timer_color = RED if time_left < 10 else WHITE
            timer_text = big_font.render(f"{int(time_left)}s", True, timer_color)
            screen.blit(timer_text, (SCREEN_WIDTH//2 - timer_text.get_width()//2, 15))
        
        # Zarobki rundy
        if round_money > 0:
            round_text = font.render(f"Runda: +${round_money:,}", True, NEON_GREEN)
            screen.blit(round_text, (SCREEN_WIDTH//2 - round_text.get_width()//2, 50))
        
        # Combo
        if combo > 1:
            combo_text = font.render(f"COMBO x{combo}!", True, NEON_PINK)
            screen.blit(combo_text, (SCREEN_WIDTH - 150, 20))
        
        # Limit (quota)
        quota_text = small_font.render(f"Cel (runda {((current_round-1)//QUOTA_INTERVAL + 1) * QUOTA_INTERVAL}): ${quota:,}", True, 
                                       GREEN if money >= quota else ORANGE)
        screen.blit(quota_text, (SCREEN_WIDTH - 200, 50))
        
        # Kulki pozostałe
        if game_state == "PLAYING":
            balls_text = font.render(f"Kulki: {balls_left}/{BALLS_PER_ROUND}", True, GOLD)
            screen.blit(balls_text, (SCREEN_WIDTH//2 - balls_text.get_width()//2 + 100, 15))
        
        # Tooltip dla kołków na planszy
        if hovered_peg and hovered_peg.type != "NORMAL":
            desc = hovered_peg.get_description()
            tooltip_surf = font.render(desc, True, WHITE)
            # Upewnij się że tooltip nie wychodzi poza ekran
            tooltip_x = min(mouse_pos[0] + 10, SCREEN_WIDTH - tooltip_surf.get_width() - 30)
            tooltip_y = max(mouse_pos[1] - 30, 10)
            tooltip_bg = pygame.Rect(tooltip_x, tooltip_y, tooltip_surf.get_width() + 20, 30)
            pygame.draw.rect(screen, (40, 40, 50), tooltip_bg, border_radius=5)
            pygame.draw.rect(screen, CYAN, tooltip_bg, 2, border_radius=5)
            screen.blit(tooltip_surf, (tooltip_bg.x + 10, tooltip_bg.y + 5))
        
        # --- STANY GRY ---
        
        if game_state == "MENU":
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            
            title = huge_font.render("BALLIONAIRE", True, GOLD)
            subtitle = big_font.render("Gambling Edition", True, NEON_PINK)
            start_text = font.render("Nacisnij SPACJE aby rozpoczac", True, WHITE)
            
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 150))
            screen.blit(subtitle, (SCREEN_WIDTH//2 - subtitle.get_width()//2, 220))
            screen.blit(start_text, (SCREEN_WIDTH//2 - start_text.get_width()//2, 550))
            
            # === MODYFIKATORY (Tribulations) ===
            mod_title = big_font.render("MODYFIKATORY GRY", True, CYAN)
            screen.blit(mod_title, (SCREEN_WIDTH//2 - mod_title.get_width()//2, 300))
            
            mod_hint = small_font.render("Kliknij aby wlaczyc/wylaczyc utrudnienia", True, GRAY)
            screen.blit(mod_hint, (SCREEN_WIDTH//2 - mod_hint.get_width()//2, 340))
            
            # Rysuj przyciski modyfikatorów
            btn_width = 180
            btn_height = 35
            btn_spacing = 10
            total_mods = len(GAME_MODIFIERS)
            start_y = 380
            
            for i, (key, mod) in enumerate(GAME_MODIFIERS.items()):
                col = i % 2
                row = i // 2
                btn_x = SCREEN_WIDTH//2 - btn_width - btn_spacing//2 + col * (btn_width + btn_spacing)
                btn_y = start_y + row * (btn_height + btn_spacing)
                
                btn_rect = pygame.Rect(btn_x, btn_y, btn_width, btn_height)
                hover = btn_rect.collidepoint(mouse_pos)
                
                # Kolor bazowany na stanie
                if mod["active"]:
                    btn_color = RED
                else:
                    btn_color = DARK_GRAY if not hover else GRAY
                
                pygame.draw.rect(screen, btn_color, btn_rect, border_radius=5)
                pygame.draw.rect(screen, WHITE if mod["active"] else GRAY, btn_rect, 2, border_radius=5)
                
                # Checkbox i nazwa
                checkbox = "[X]" if mod["active"] else "[ ]"
                btn_text = small_font.render(f"{checkbox} {mod['name']}", True, WHITE)
                screen.blit(btn_text, (btn_rect.x + 10, btn_rect.centery - btn_text.get_height()//2))
                
                # Tooltip on hover
                if hover:
                    tooltip = small_font.render(mod["desc"], True, WHITE)
                    tooltip_bg = pygame.Rect(mouse_pos[0] + 10, mouse_pos[1] - 25, tooltip.get_width() + 10, 22)
                    pygame.draw.rect(screen, (40, 40, 50), tooltip_bg, border_radius=3)
                    screen.blit(tooltip, (tooltip_bg.x + 5, tooltip_bg.y + 3))
            
        elif game_state == "SHOP":
            # Panel sklepu - dopasowany do ekranu
            pygame.draw.rect(screen, (30, 30, 40), (20, 620, SCREEN_WIDTH - 40, 170), border_radius=10)
            
            title = big_font.render("WYBIERZ BONUS", True, GOLD)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 625))
            
            # Hovered option for tooltip
            hovered_shop_option = None
            
            # 3 opcje bonusów - wycentrowane
            option_width = 150
            option_spacing = 20
            total_options_width = 3 * option_width + 2 * option_spacing
            start_x = (SCREEN_WIDTH - total_options_width) // 2
            
            for i, opt in enumerate(reroll_system.current_options):
                rect = pygame.Rect(start_x + i * (option_width + option_spacing), 665, option_width, 55)
                hover = rect.collidepoint(mouse_pos)
                
                if hover:
                    hovered_shop_option = opt
                
                # Kolor bazowany na typie
                if opt in ["BOMB", "SKULL"]:
                    color = RED
                elif opt in ["DIAMOND", "MULTIPLIER"]:
                    color = GOLD
                else:
                    color = BLUE
                    
                pygame.draw.rect(screen, color if hover else GRAY, rect, border_radius=8)
                pygame.draw.rect(screen, WHITE, rect, 2, border_radius=8)
                
                text = font.render(opt, True, WHITE)
                screen.blit(text, (rect.centerx - text.get_width()//2, rect.centery - text.get_height()//2))
            
            # Przyciski po prawej - mniejsze i niżej
            # Reroll button
            reroll_rect = pygame.Rect(SCREEN_WIDTH - 130, 665, 100, 35)
            can_reroll = money >= reroll_system.reroll_cost
            pygame.draw.rect(screen, PURPLE if can_reroll else DARK_GRAY, reroll_rect, border_radius=5)
            reroll_text = small_font.render(f"Reroll ${reroll_system.reroll_cost}", True, WHITE if can_reroll else GRAY)
            screen.blit(reroll_text, (reroll_rect.centerx - reroll_text.get_width()//2, 
                                      reroll_rect.centery - reroll_text.get_height()//2))
            
            # Skip button
            skip_rect = pygame.Rect(SCREEN_WIDTH - 130, 710, 100, 35)
            pygame.draw.rect(screen, (80, 80, 80), skip_rect, border_radius=5)
            skip_text = small_font.render("Pomiń →", True, WHITE)
            screen.blit(skip_text, (skip_rect.centerx - skip_text.get_width()//2, 
                                   skip_rect.centery - skip_text.get_height()//2))
            
            # Tooltip dla opcji sklepu
            if hovered_shop_option and hovered_shop_option in BLOCK_DESCRIPTIONS:
                desc = BLOCK_DESCRIPTIONS[hovered_shop_option]
                tooltip_surf = font.render(desc, True, WHITE)
                tooltip_x = max(10, min(mouse_pos[0] - tooltip_surf.get_width()//2, SCREEN_WIDTH - tooltip_surf.get_width() - 30))
                tooltip_bg = pygame.Rect(tooltip_x, 755, tooltip_surf.get_width() + 20, 30)
                pygame.draw.rect(screen, (40, 40, 50), tooltip_bg, border_radius=5)
                pygame.draw.rect(screen, NEON_GREEN, tooltip_bg, 2, border_radius=5)
                screen.blit(tooltip_surf, (tooltip_bg.x + 10, tooltip_bg.y + 5))
            
            # Przycisk usuwania przedmiotu - po lewej stronie
            remove_rect = pygame.Rect(30, 665, 100, 55)
            remove_hover = remove_rect.collidepoint(mouse_pos)
            pygame.draw.rect(screen, RED if remove_hover else (100, 40, 40), remove_rect, border_radius=8)
            pygame.draw.rect(screen, WHITE, remove_rect, 2, border_radius=8)
            remove_text = small_font.render("USUŃ", True, WHITE)
            remove_text2 = small_font.render("PRZEDMIOT", True, WHITE)
            screen.blit(remove_text, (remove_rect.centerx - remove_text.get_width()//2, remove_rect.y + 12))
            screen.blit(remove_text2, (remove_rect.centerx - remove_text2.get_width()//2, remove_rect.y + 30))
            
        elif game_state == "PLACING":
            hint = font.render(f"Kliknij na kołek aby umieścić {selected_peg_type}", True, NEON_GREEN)
            screen.blit(hint, (SCREEN_WIDTH//2 - hint.get_width()//2, 750))
            
            cancel = small_font.render("Prawy przycisk = anuluj", True, GRAY)
            screen.blit(cancel, (SCREEN_WIDTH//2 - cancel.get_width()//2, 775))
        
        elif game_state == "REMOVING":
            # Podświetl special kołki na czerwono
            for peg in pegs:
                if peg.type != "NORMAL":
                    pygame.draw.circle(screen, RED, (int(peg.pos.x), int(peg.pos.y)), peg.radius + 5, 3)
            
            hint = font.render("Kliknij na ulepszenie aby je USUNĄĆ", True, RED)
            screen.blit(hint, (SCREEN_WIDTH//2 - hint.get_width()//2, 750))
            
            cancel = small_font.render("Prawy przycisk = anuluj", True, GRAY)
            screen.blit(cancel, (SCREEN_WIDTH//2 - cancel.get_width()//2, 775))
        
        elif game_state == "BALL_SHOP":
            # Panel sklepu po każdej kulce - z cenami!
            pygame.draw.rect(screen, (30, 30, 40), (20, 620, SCREEN_WIDTH - 40, 170), border_radius=10)
            
            title = big_font.render(f"SKLEP (Kulki: {balls_left}/{BALLS_PER_ROUND})", True, GOLD)
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 625))
            
            # Opcje z cenami
            option_width = 150
            option_spacing = 20
            total_options_width = 3 * option_width + 2 * option_spacing
            start_x = (SCREEN_WIDTH - total_options_width) // 2
            
            hovered_shop_option = None
            
            for i, opt in enumerate(reroll_system.current_options):
                rect = pygame.Rect(start_x + i * (option_width + option_spacing), 665, option_width, 55)
                hover = rect.collidepoint(mouse_pos)
                
                if hover:
                    hovered_shop_option = opt
                
                # Cena bazowana na tierze
                tier = reroll_system.get_tier(opt)
                price = reroll_system.get_price(opt, current_round)
                
                # Kolor bazowany na tierze
                tier_colors = {0: RED, 1: GRAY, 2: BLUE, 3: PURPLE, 4: GOLD, 5: NEON_PINK}
                color = tier_colors.get(tier, GRAY)
                can_afford = money >= price
                
                pygame.draw.rect(screen, color if hover and can_afford else (60, 60, 70), rect, border_radius=8)
                pygame.draw.rect(screen, WHITE if can_afford else RED, rect, 2, border_radius=8)
                
                # Nazwa i cena
                name_text = small_font.render(opt, True, WHITE)
                price_text = small_font.render(f"${price}" if price > 0 else "FREE", True, NEON_GREEN if can_afford else RED)
                
                screen.blit(name_text, (rect.centerx - name_text.get_width()//2, rect.y + 8))
                screen.blit(price_text, (rect.centerx - price_text.get_width()//2, rect.y + 30))
            
            # Reroll button
            reroll_rect = pygame.Rect(SCREEN_WIDTH - 130, 665, 100, 35)
            can_reroll = money >= reroll_system.reroll_cost
            pygame.draw.rect(screen, PURPLE if can_reroll else DARK_GRAY, reroll_rect, border_radius=5)
            reroll_text = small_font.render(f"Reroll ${reroll_system.reroll_cost}", True, WHITE if can_reroll else GRAY)
            screen.blit(reroll_text, (reroll_rect.centerx - reroll_text.get_width()//2, 
                                      reroll_rect.centery - reroll_text.get_height()//2))
            
            # Skip button (kontynuuj)
            skip_rect = pygame.Rect(SCREEN_WIDTH - 130, 710, 100, 35)
            pygame.draw.rect(screen, NEON_GREEN, skip_rect, border_radius=5)
            skip_text = small_font.render("GRAJ >", True, BLACK)
            screen.blit(skip_text, (skip_rect.centerx - skip_text.get_width()//2, 
                                   skip_rect.centery - skip_text.get_height()//2))
            
            # EDIT button (przenoś ulepszenia)
            edit_rect = pygame.Rect(30, 665, 80, 35)
            edit_hover = edit_rect.collidepoint(mouse_pos)
            pygame.draw.rect(screen, CYAN if edit_hover else (60, 120, 120), edit_rect, border_radius=5)
            edit_text = small_font.render("EDYTUJ", True, WHITE)
            screen.blit(edit_text, (edit_rect.centerx - edit_text.get_width()//2, 
                                   edit_rect.centery - edit_text.get_height()//2))
            
            # REMOVE button (usuń ulepszenia)
            remove_rect = pygame.Rect(30, 710, 80, 35)
            remove_hover = remove_rect.collidepoint(mouse_pos)
            pygame.draw.rect(screen, RED if remove_hover else (120, 60, 60), remove_rect, border_radius=5)
            remove_text = small_font.render("USUŃ", True, WHITE)
            screen.blit(remove_text, (remove_rect.centerx - remove_text.get_width()//2, 
                                     remove_rect.centery - remove_text.get_height()//2))
            
            # Tooltip
            if hovered_shop_option and hovered_shop_option in BLOCK_DESCRIPTIONS:
                desc = BLOCK_DESCRIPTIONS[hovered_shop_option]
                tooltip_surf = font.render(desc, True, WHITE)
                tooltip_x = max(10, min(mouse_pos[0] - tooltip_surf.get_width()//2, SCREEN_WIDTH - tooltip_surf.get_width() - 30))
                tooltip_bg = pygame.Rect(tooltip_x, 755, tooltip_surf.get_width() + 20, 30)
                pygame.draw.rect(screen, (40, 40, 50), tooltip_bg, border_radius=5)
                pygame.draw.rect(screen, NEON_GREEN, tooltip_bg, 2, border_radius=5)
                screen.blit(tooltip_surf, (tooltip_bg.x + 10, tooltip_bg.y + 5))
        
        elif game_state == "EDITING":
            # Tryb edycji - przenoś ulepszenia między kołkami
            pygame.draw.rect(screen, (30, 40, 50), (20, 620, SCREEN_WIDTH - 40, 70), border_radius=10)
            
            if editing_peg is None:
                hint = font.render("Kliknij na ULEPSZENIE aby je przenieść", True, CYAN)
            else:
                hint = font.render(f"Kliknij na PUSTY kołek aby umieścić {editing_peg.type}", True, NEON_GREEN)
            screen.blit(hint, (SCREEN_WIDTH//2 - hint.get_width()//2, 635))
            
            # Podświetl special kołki
            for peg in pegs:
                if peg.type != "NORMAL":
                    color = NEON_GREEN if peg == editing_peg else CYAN
                    pygame.draw.circle(screen, color, (int(peg.pos.x), int(peg.pos.y)), peg.radius + 5, 3)
            
            # Anuluj / Zakończ
            cancel_rect = pygame.Rect(SCREEN_WIDTH//2 - 60, 665, 120, 30)
            pygame.draw.rect(screen, ORANGE, cancel_rect, border_radius=5)
            cancel_text = small_font.render("ZAKOŃCZ", True, WHITE)
            screen.blit(cancel_text, (cancel_rect.centerx - cancel_text.get_width()//2, cancel_rect.centery - cancel_text.get_height()//2))
            
        elif game_state == "ROUND_END":
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            
            title = big_font.render("KONIEC RUNDY!", True, GOLD)
            earned_text = big_font.render(f"Zarobiono: ${round_money:,}", True, NEON_GREEN)
            total = font.render(f"Suma: ${money:,}", True, WHITE)
            
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 220))
            screen.blit(earned_text, (SCREEN_WIDTH//2 - earned_text.get_width()//2, 270))
            screen.blit(total, (SCREEN_WIDTH//2 - total.get_width()//2, 320))
            
            # Progress bar - rundy do limitu
            next_quota_round = ((current_round - 1) // QUOTA_INTERVAL + 1) * QUOTA_INTERVAL
            rounds_until_quota = next_quota_round - current_round
            rounds_in_cycle = current_round % QUOTA_INTERVAL
            if rounds_in_cycle == 0:
                rounds_in_cycle = QUOTA_INTERVAL
            
            # Pasek rund
            bar_width = 400
            bar_height = 25
            bar_x = (SCREEN_WIDTH - bar_width) // 2
            bar_y = 370
            
            round_progress = rounds_in_cycle / QUOTA_INTERVAL
            pygame.draw.rect(screen, DARK_GRAY, (bar_x, bar_y, bar_width, bar_height), border_radius=5)
            pygame.draw.rect(screen, ORANGE, (bar_x, bar_y, int(bar_width * round_progress), bar_height), border_radius=5)
            pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 2, border_radius=5)
            
            round_label = font.render(f"Runda {current_round} / {next_quota_round} (zostało: {rounds_until_quota})", True, WHITE)
            screen.blit(round_label, (SCREEN_WIDTH//2 - round_label.get_width()//2, bar_y + 30))
            
            # Pasek punktów vs cel
            bar_y2 = 430
            money_progress = min(1.0, money / quota)
            pygame.draw.rect(screen, DARK_GRAY, (bar_x, bar_y2, bar_width, bar_height), border_radius=5)
            progress_color = NEON_GREEN if money >= quota else GOLD
            pygame.draw.rect(screen, progress_color, (bar_x, bar_y2, int(bar_width * money_progress), bar_height), border_radius=5)
            pygame.draw.rect(screen, WHITE, (bar_x, bar_y2, bar_width, bar_height), 2, border_radius=5)
            
            quota_label = font.render(f"${money:,} / ${quota:,} {'✓' if money >= quota else ''}", True, 
                                      NEON_GREEN if money >= quota else WHITE)
            screen.blit(quota_label, (SCREEN_WIDTH//2 - quota_label.get_width()//2, bar_y2 + 30))
            
            cont = small_font.render("Kliknij aby kontynuować", True, GRAY)
            screen.blit(cont, (SCREEN_WIDTH//2 - cont.get_width()//2, 520))
            
        elif game_state == "QUOTA_CHECK":
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 200))
            screen.blit(overlay, (0, 0))
            
            if money >= quota:
                title = big_font.render("✓ LIMIT OSIĄGNIĘTY!", True, NEON_GREEN)
                msg = font.render(f"Wymagane: ${quota:,} | Masz: ${money:,}", True, WHITE)
                cont = small_font.render("Kliknij aby kontynuować", True, GRAY)
            else:
                title = big_font.render("✗ LIMIT NIE OSIĄGNIĘTY!", True, RED)
                msg = font.render(f"Wymagane: ${quota:,} | Masz: ${money:,}", True, WHITE)
                cont = small_font.render("Kliknij aby zakończyć", True, GRAY)
            
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 300))
            screen.blit(msg, (SCREEN_WIDTH//2 - msg.get_width()//2, 370))
            screen.blit(cont, (SCREEN_WIDTH//2 - cont.get_width()//2, 450))
            
        elif game_state == "GAME_OVER":
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 220))
            screen.blit(overlay, (0, 0))
            
            title = huge_font.render("GAME OVER", True, RED)
            msg = font.render(f"Dotarłeś do rundy {current_round} z ${money:,}", True, WHITE)
            hint = small_font.render("Naciśnij ESC aby spróbować ponownie", True, GRAY)
            
            screen.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 300))
            screen.blit(msg, (SCREEN_WIDTH//2 - msg.get_width()//2, 400))
            screen.blit(hint, (SCREEN_WIDTH//2 - hint.get_width()//2, 500))
        
        pygame.display.flip()
    
    pygame.quit()


if __name__ == "__main__":
    main()
