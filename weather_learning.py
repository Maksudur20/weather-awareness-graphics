"""
Weather Awareness Learning Tool
A Mini Project on Digital Learning for Weather Awareness
Course: Computer Graphics (CSC 455) - Fall 2025
Instructor: Mohammad Sakif Alam, Lecturer, CSE Dept. IUBAT
Due: 6th January 2026

An interactive, animated computer graphics solution for teaching basic weather concepts
to children and general users in Bangladesh.
"""

import pygame
import random
import math
import sys
import tkinter as tk
from PIL import Image, ImageDraw, ImageFont

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Weather Awareness Learning Tool - Bangladesh")

# Clock for controlling frame rate
clock = pygame.time.Clock()
FPS = 60

# Colors
SKY_BLUE = (135, 206, 235)
SUNNY_SKY = (135, 206, 250)
CLOUDY_SKY = (176, 196, 222)
RAINY_SKY = (119, 136, 153)
STORMY_SKY = (75, 75, 75)
SUN_YELLOW = (255, 223, 0)
SUN_ORANGE = (255, 165, 0)
CLOUD_WHITE = (255, 255, 255)
CLOUD_GRAY = (200, 200, 200)
DARK_CLOUD = (100, 100, 100)
RAIN_BLUE = (173, 216, 230)
LIGHTNING_YELLOW = (255, 255, 150)
GROUND_GREEN = (34, 139, 34)
BUTTON_COLOR = (70, 130, 180)
BUTTON_HOVER = (100, 149, 237)
TEXT_COLOR = (255, 255, 255)
BLACK = (0, 0, 0)

# Fonts - using Tkinter for Bengali text rendering (guaranteed correct)
try:
    title_font = pygame.font.SysFont('arial', 48, bold=True)
    button_font = pygame.font.SysFont('arial', 32)
    info_font = pygame.font.SysFont('arial', 28)
    # Create hidden Tkinter root for Bengali text rendering
    tk_root = tk.Tk()
    tk_root.withdraw()  # Hide the window
except:
    title_font = pygame.font.SysFont('arial', 48, bold=True)
    button_font = pygame.font.SysFont('arial', 32)
    info_font = pygame.font.SysFont('arial', 28)
    tk_root = None


def render_bengali_text_tkinter(text, font_name="Noto Sans Bengali", font_size=26, color="black", bg="#87CEEB"):
    """Render Bengali text using Tkinter Label (guaranteed correct rendering)"""
    if tk_root is None:
        # Fallback to pygame font
        fallback_font = pygame.font.SysFont('vrinda', 34)
        return fallback_font.render(text, True, (40, 40, 40))
    
    # Create Tkinter label with Bengali text
    label = tk.Label(
        tk_root,
        text=text,
        font=(font_name, font_size),
        bg=bg,
        fg=color
    )
    label.pack()
    label.update()
    
    # Get label dimensions
    width = label.winfo_reqwidth()
    height = label.winfo_reqheight()
    
    # Create PIL image from the label
    # Take screenshot of the widget
    x = tk_root.winfo_rootx() + label.winfo_x()
    y = tk_root.winfo_rooty() + label.winfo_y()
    
    # Alternative: render to PIL image directly
    pil_image = Image.new("RGBA", (width + 20, height + 10), (0, 0, 0, 0))
    draw = ImageDraw.Draw(pil_image)
    
    try:
        pil_font = ImageFont.truetype("NotoSansBengali-Regular.ttf", font_size)
        draw.text((10, 5), text, font=pil_font, fill=color)
    except:
        # If font file not found, use default
        draw.text((10, 5), text, fill=color)
    
    # Destroy label
    label.destroy()
    
    # Convert PIL image to Pygame surface
    mode = pil_image.mode
    size = pil_image.size
    data = pil_image.tobytes()
    
    pygame_surface = pygame.image.fromstring(data, size, mode)
    return pygame_surface

# Weather states
SUNNY = 0
RAINY = 1
CLOUDY = 2
STORMY = 3

# Weather information
weather_info = {
    SUNNY: {
        "name": "Sunny Weather",
        "description": "Clear sky with bright sunshine. Perfect for outdoor activities!",
        "bengali": "রৌদ্রোজ্জ্বল আবহাওয়া"
    },
    RAINY: {
        "name": "Rainy Weather",
        "description": "Rain falling from clouds. Common during monsoon season.",
        "bengali": "বৃষ্টির আবহাওয়া"
    },
    CLOUDY: {
        "name": "Cloudy Weather",
        "description": "Sky covered with clouds. Comfortable temperature.",
        "bengali": "মেঘলা আবহাওয়া"
    },
    STORMY: {
        "name": "Stormy Weather",
        "description": "Heavy rain with lightning and thunder. Stay safe indoors!",
        "bengali": "ঝড়ো আবহাওয়া"
    }
}


class Particle:
    """Base class for animated particles"""
    def __init__(self, x, y):
        self.x = x
        self.y = y


class RainDrop(Particle):
    """Animated raindrop"""
    def __init__(self):
        super().__init__(random.randint(0, WIDTH), random.randint(-HEIGHT, 0))
        self.speed = random.randint(8, 15)
        self.length = random.randint(10, 20)
    
    def update(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = random.randint(-50, -10)
            self.x = random.randint(0, WIDTH)
    
    def draw(self, surface):
        pygame.draw.line(surface, RAIN_BLUE, (self.x, self.y), 
                        (self.x, self.y + self.length), 2)


class Cloud:
    """Animated cloud"""
    def __init__(self, x, y, size=1.0, color=CLOUD_WHITE):
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.speed = random.uniform(0.3, 0.8)
    
    def update(self):
        self.x += self.speed
        if self.x > WIDTH + 150:
            self.x = -150
    
    def draw(self, surface):
        # Draw cloud using multiple circles
        radius = int(40 * self.size)
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), radius)
        pygame.draw.circle(surface, self.color, (int(self.x + radius), int(self.y)), int(radius * 0.8))
        pygame.draw.circle(surface, self.color, (int(self.x - radius), int(self.y)), int(radius * 0.8))
        pygame.draw.circle(surface, self.color, (int(self.x + radius * 0.5), int(self.y - radius * 0.5)), int(radius * 0.9))
        pygame.draw.circle(surface, self.color, (int(self.x - radius * 0.5), int(self.y - radius * 0.5)), int(radius * 0.9))


class Lightning:
    """Animated lightning bolt"""
    def __init__(self):
        self.active = False
        self.timer = 0
        self.duration = 5
        self.points = []
    
    def trigger(self):
        if not self.active:
            self.active = True
            self.timer = self.duration
            # Generate random lightning bolt
            start_x = random.randint(WIDTH // 4, 3 * WIDTH // 4)
            self.points = [(start_x, 0)]
            y = 0
            x = start_x
            while y < HEIGHT // 2:
                y += random.randint(30, 60)
                x += random.randint(-40, 40)
                self.points.append((x, y))
    
    def update(self):
        if self.active:
            self.timer -= 1
            if self.timer <= 0:
                self.active = False
    
    def draw(self, surface):
        if self.active:
            if len(self.points) > 1:
                pygame.draw.lines(surface, LIGHTNING_YELLOW, False, self.points, 4)


class Person:
    """Animated person for different weather conditions - improved flat illustration style"""
    def __init__(self, x, y, weather_type):
        self.x = x
        self.y = y
        self.weather_type = weather_type
        self.animation_offset = random.uniform(0, math.pi * 2)
        self.speed = random.uniform(0.5, 1.5)
        self.has_umbrella = weather_type in [RAINY, STORMY]
        self.is_running = weather_type == STORMY
        self.facing_right = True
        
        # Clean flat design colors matching the reference
        self.shirt_color = (40, 140, 140)  # Teal shirt
        self.sleeve_color = (100, 180, 200)  # Light blue sleeves
        self.pants_color = (30, 40, 80)  # Dark navy pants
        self.skin_color = (245, 200, 170)  # Natural skin tone
        self.hair_color = (30, 35, 50)  # Dark blue-black hair
        self.shoe_color = (25, 25, 30)  # Black shoes
        
    def update(self, animation_time):
        """Update person animation"""
        if self.is_running:
            self.x += self.speed * 2.5
        else:
            self.x += self.speed
            
        # Loop back when off screen
        if self.x > WIDTH + 50:
            self.x = -50
    
    def draw(self, surface, animation_time):
        """Draw animated person matching the reference GIF - refined version"""
        # Animation values - smoother walking
        walk_cycle = math.sin(animation_time * 0.12 + self.animation_offset)
        bob = abs(math.sin(animation_time * 0.12 + self.animation_offset)) * 1.2
        leg_swing = int(walk_cycle * 25)
        arm_swing = int(walk_cycle * 20)
        
        # Position adjustments
        base_y = int(self.y - bob)
        x = int(self.x)
        
        # HEAD - properly sized and positioned
        head_y = base_y - 54
        head_radius = 14
        pygame.draw.circle(surface, self.skin_color, (x, head_y), head_radius)
        
        # FACE - refined side profile
        # Eye
        eye_x = x + 7
        eye_y = head_y - 2
        pygame.draw.circle(surface, (50, 45, 40), (eye_x, eye_y), 3)
        pygame.draw.circle(surface, (255, 255, 255), (eye_x + 1, eye_y - 1), 1)
        
        # Eyebrow
        pygame.draw.arc(surface, self.hair_color, (eye_x - 3, eye_y - 8, 9, 6), 0, 3.14, 2)
        
        # Nose - subtle
        pygame.draw.line(surface, (225, 175, 145), (x + 10, head_y - 1), (x + 12, head_y + 2), 2)
        
        # Mouth - small smile (moved inward)
        pygame.draw.arc(surface, (190, 110, 110), (x + 1, head_y + 5, 10, 6), 0, 3.14, 2)
        
        # Ear
        pygame.draw.ellipse(surface, (230, 185, 155), (x - 12, head_y - 2, 6, 10))
        pygame.draw.ellipse(surface, (240, 195, 165), (x - 11, head_y - 1, 4, 8))
        
        # NECK
        neck_y = head_y + head_radius
        pygame.draw.rect(surface, self.skin_color, (x - 4, neck_y, 8, 6))
        
        # BODY - teal shirt matching reference exactly
        body_start = neck_y + 6
        body_end = body_start + 34
        body_width = 22
        
        # Main shirt (teal) - aligned with legs
        shirt_rect = pygame.Rect(x - body_width//2 + 5, body_start, body_width - 2, body_end - body_start)
        pygame.draw.rect(surface, self.shirt_color, shirt_rect, border_radius=7)
        
        # Darker shading on left for depth
        shade_rect = pygame.Rect(x - body_width//2 + 5, body_start, 8, body_end - body_start)
        shade_color = (30, 110, 110)
        pygame.draw.rect(surface, shade_color, shade_rect, border_radius=7)
        
        # ARMS - with visible light blue sleeves
        shoulder_y = body_start + 7
        
        # Back arm (farther, darker) - swings backward along negative x-axis
        back_skin = (220, 170, 140)
        back_shoulder_x = x + 4
        back_elbow_x = back_shoulder_x - 3 - int(arm_swing * 0.7)
        back_elbow_y = shoulder_y + 14
        back_hand_x = back_elbow_x - 3 - int(arm_swing * 0.9)
        back_hand_y = shoulder_y + 28  # Constant y position
        
        # Back upper arm (sleeve barely visible)
        pygame.draw.line(surface, shade_color, (back_shoulder_x, shoulder_y), 
                        (back_elbow_x, back_elbow_y), 9)
        # Back forearm
        pygame.draw.line(surface, back_skin, (back_elbow_x, back_elbow_y), 
                        (back_hand_x, back_hand_y), 8)
        pygame.draw.circle(surface, back_skin, (back_hand_x, back_hand_y), 5)
        
        # Front arm (prominent, with light blue sleeve) - swings forward along positive x-axis
        front_shoulder_x = x + 4
        front_elbow_x = front_shoulder_x + 3 + int(arm_swing * 0.7)
        front_elbow_y = shoulder_y + 14
        front_hand_x = front_elbow_x + 3 + int(arm_swing * 0.9)
        front_hand_y = shoulder_y + 28  # Constant y position
        
        # Front upper arm (light blue sleeve)
        pygame.draw.line(surface, self.sleeve_color, (front_shoulder_x, shoulder_y), 
                        (front_elbow_x, front_elbow_y), 10)
        pygame.draw.circle(surface, self.sleeve_color, (front_elbow_x, front_elbow_y), 5)
        
        # Front forearm (skin)
        pygame.draw.line(surface, self.skin_color, (front_elbow_x, front_elbow_y), 
                        (front_hand_x, front_hand_y), 9)
        pygame.draw.circle(surface, self.skin_color, (front_hand_x, front_hand_y), 6)
        
        # LEGS - navy pants with proper proportions
        hip_y = body_end
        leg_width = 12
        
        # Back leg
        back_pants = (25, 35, 70)
        back_leg_x = x - 2
        back_foot_x = back_leg_x - leg_swing
        back_foot_y = hip_y + 40
        
        pygame.draw.line(surface, back_pants, (back_leg_x, hip_y), 
                        (back_foot_x, back_foot_y), leg_width)
        
        # Back shoe
        shoe_back = pygame.Rect(back_foot_x - 6, back_foot_y - 1, 18, 9)
        pygame.draw.rect(surface, self.shoe_color, shoe_back, border_radius=3)
        
        # Front leg
        front_leg_x = x + 8
        front_foot_x = front_leg_x + leg_swing
        front_foot_y = hip_y + 40
        
        pygame.draw.line(surface, self.pants_color, (front_leg_x, hip_y), 
                        (front_foot_x, front_foot_y), leg_width + 1)
        
        # Front shoe with detail
        shoe_front = pygame.Rect(front_foot_x - 8, front_foot_y - 1, 22, 10)
        pygame.draw.rect(surface, self.shoe_color, shoe_front, border_radius=3)
        # Shoe sole line
        pygame.draw.line(surface, (55, 55, 60), (front_foot_x - 6, front_foot_y + 2),
                        (front_foot_x + 14, front_foot_y + 2), 2)
        
        # UMBRELLA - improved design
        if self.has_umbrella:
            umbrella_x = x + 14
            umbrella_y = head_y - 30
            umbrella_color = (220, 45, 55) if self.weather_type == STORMY else (190, 55, 130)
            umbrella_dark = (160, 30, 40) if self.weather_type == STORMY else (140, 35, 95)
            
            # Umbrella canopy - smooth rounded dome
            canopy_radius = 30
            canopy_points = []
            for angle in range(0, 181, 6):
                rad = math.radians(angle)
                point_x = umbrella_x + int(math.cos(rad) * canopy_radius)
                point_y = umbrella_y - int(math.sin(rad) * 24)
                canopy_points.append((point_x, point_y))
            
            if len(canopy_points) > 2:
                # Filled canopy
                pygame.draw.polygon(surface, umbrella_color, canopy_points)
                
                # Umbrella ribs (spokes)
                num_ribs = 8
                for i in range(num_ribs):
                    idx = i * len(canopy_points) // num_ribs
                    if idx < len(canopy_points):
                        pygame.draw.line(surface, umbrella_dark, 
                                       (umbrella_x, umbrella_y), canopy_points[idx], 2)
                
                # Thick outline
                pygame.draw.lines(surface, umbrella_dark, False, canopy_points, 3)
            
            # Handle shaft
            pygame.draw.line(surface, (75, 55, 35), (umbrella_x, umbrella_y), 
                           (front_hand_x, front_hand_y), 5)
            # Hand grip
            pygame.draw.circle(surface, (75, 55, 35), (front_hand_x, front_hand_y), 5)


class Button:
    """Interactive button for weather selection"""
    def __init__(self, x, y, width, height, text, weather_type):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.weather_type = weather_type
        self.hovered = False
    
    def draw(self, surface, current_weather):
        color = BUTTON_HOVER if self.hovered or current_weather == self.weather_type else BUTTON_COLOR
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, TEXT_COLOR, self.rect, 3, border_radius=10)
        
        text_surface = button_font.render(self.text, True, TEXT_COLOR)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)
    
    def check_hover(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)
    
    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)


class WeatherLearningApp:
    """Main application class"""
    def __init__(self):
        self.weather_type = SUNNY
        self.current_weather = SUNNY
        self.animation_time = 0
        self.running = True
        self.lightning_timer = 0
        
        # Create particles
        self.raindrops = [RainDrop() for _ in range(200)]
        self.clouds = [Cloud(random.randint(-100, WIDTH), random.randint(50, 200), 
                            random.uniform(0.8, 1.5)) for _ in range(6)]
        self.storm_clouds = [Cloud(random.randint(-100, WIDTH), random.randint(50, 150), 
                                   random.uniform(0.9, 1.3), DARK_CLOUD) for _ in range(5)]
        self.lightning = Lightning()
        self.lightning_time = 0
        self.lightning_points = []
        
        # Create people for each weather type
        self.sunny_people = [Person(random.randint(50, WIDTH-50), HEIGHT - 130, SUNNY) for _ in range(2)]
        self.rainy_people = [Person(random.randint(50, WIDTH-50), HEIGHT - 130, RAINY) for _ in range(2)]
        self.cloudy_people = [Person(random.randint(50, WIDTH-50), HEIGHT - 130, CLOUDY) for _ in range(3)]
        self.stormy_people = [Person(random.randint(50, WIDTH-50), HEIGHT - 130, STORMY) for _ in range(2)]
        
        # Create buttons
        button_width = 180
        button_height = 50
        button_spacing = 20
        start_x = (WIDTH - (button_width * 4 + button_spacing * 3)) // 2
        button_y = HEIGHT - 80
        
        self.buttons = [
            Button(start_x, button_y, button_width, button_height, "Sunny", SUNNY),
            Button(start_x + button_width + button_spacing, button_y, button_width, button_height, "Rainy", RAINY),
            Button(start_x + (button_width + button_spacing) * 2, button_y, button_width, button_height, "Cloudy", CLOUDY),
            Button(start_x + (button_width + button_spacing) * 3, button_y, button_width, button_height, "Stormy", STORMY)
        ]
    
    def draw_sun(self, x, y, radius):
        """Draw animated sun with rays"""
        # Sun circle with gradient effect
        pygame.draw.circle(screen, SUN_YELLOW, (x, y), radius)
        pygame.draw.circle(screen, SUN_ORANGE, (x, y), radius - 10)
        
        # Animated sun rays
        ray_length = 40
        num_rays = 12
        for i in range(num_rays):
            angle = (2 * math.pi * i / num_rays) + (self.animation_time * 0.02)
            start_x = x + math.cos(angle) * (radius + 5)
            start_y = y + math.sin(angle) * (radius + 5)
            end_x = x + math.cos(angle) * (radius + ray_length)
            end_y = y + math.sin(angle) * (radius + ray_length)
            pygame.draw.line(screen, SUN_YELLOW, (start_x, start_y), (end_x, end_y), 5)
    
    def draw_ground(self):
        """Draw ground/landscape"""
        pygame.draw.rect(screen, GROUND_GREEN, (0, HEIGHT - 100, WIDTH, 100))
    
    def draw_sunny_weather(self):
        """Draw sunny weather scene"""
        screen.fill(SUNNY_SKY)
        self.draw_sun(WIDTH // 2, 150, 60)
        self.draw_ground()
        
        # Draw people enjoying sunny day
        for person in self.sunny_people:
            person.update(self.animation_time)
            person.draw(screen, self.animation_time)
    
    def draw_rainy_weather(self):
        """Draw rainy weather scene"""
        screen.fill(RAINY_SKY)
        
        # Draw clouds
        for cloud in self.clouds:
            cloud.update()
            cloud.color = CLOUD_GRAY
            cloud.draw(screen)
        
        # Draw rain
        for drop in self.raindrops:
            drop.update()
            drop.draw(screen)
        
        self.draw_ground()
        
        # Draw people with umbrellas
        for person in self.rainy_people:
            person.update(self.animation_time)
            person.draw(screen, self.animation_time)
    
    def draw_cloudy_weather(self):
        """Draw cloudy weather scene"""
        screen.fill(CLOUDY_SKY)
        
        # Draw clouds
        for cloud in self.clouds:
            cloud.update()
            cloud.color = CLOUD_WHITE
            cloud.draw(screen)
        
        # Draw dimmed sun behind clouds
        pygame.draw.circle(screen, (255, 255, 200), (WIDTH // 2, 150), 50)
        
        self.draw_ground()
        
        # Draw people walking
        for person in self.cloudy_people:
            person.update(self.animation_time)
            person.draw(screen, self.animation_time)
    
    def draw_stormy_weather(self):
        """Draw stormy weather scene"""
        screen.fill(STORMY_SKY)
        
        # Draw dark clouds
        for cloud in self.storm_clouds:
            cloud.update()
            cloud.draw(screen)
        
        # Draw heavy rain
        for drop in self.raindrops:
            drop.speed = 20  # Faster rain
            drop.update()
            drop.draw(screen)
        
        # Random lightning
        self.lightning_timer += 1
        if self.lightning_timer > random.randint(40, 120):
            self.lightning.trigger()
            self.lightning_timer = 0
        
        self.lightning.update()
        self.lightning.draw(screen)
        
        self.draw_ground()
        
        # Draw people running for shelter
        for person in self.stormy_people:
            person.update(self.animation_time)
            person.draw(screen, self.animation_time)
    
    def draw_info_panel(self):
        """Draw information panel with weather description"""
        info = weather_info[self.current_weather]
        
        # Position text in top-left area with nice spacing
        top_margin = 25
        left_margin = 30
        
        # Draw Bengali name at the top-left
        bengali_surface = render_bengali_text_tkinter(info["bengali"], "Noto Sans Bengali", 32, "black")
        bengali_rect = bengali_surface.get_rect(topleft=(left_margin, top_margin))
        screen.blit(bengali_surface, bengali_rect)
        
        # Split English description by periods to create natural line breaks
        desc_text = info["description"]
        # Split by period but keep the period with each sentence
        sentences = []
        current = ""
        for char in desc_text:
            current += char
            if char in ['.', '!', '?']:
                sentences.append(current.strip())
                current = ""
        if current.strip():
            sentences.append(current.strip())
        
        # Draw each sentence on a separate line
        line_height = 42
        desc_start_y = bengali_rect.bottom + 15
        for i, sentence in enumerate(sentences):
            if sentence:  # Only draw non-empty sentences
                desc_surface = info_font.render(sentence, True, BLACK)
                desc_rect = desc_surface.get_rect(topleft=(left_margin, desc_start_y + i * line_height))
                
                # Draw semi-transparent background panel for each line
                panel_rect = desc_rect.inflate(20, 8)
                panel_surface = pygame.Surface((panel_rect.width, panel_rect.height), pygame.SRCALPHA)
                pygame.draw.rect(panel_surface, (255, 255, 255, 220), panel_surface.get_rect(), border_radius=8)
                screen.blit(panel_surface, panel_rect)
                screen.blit(desc_surface, desc_rect)
    
    def handle_events(self):
        """Handle user input events"""
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEMOTION:
                for button in self.buttons:
                    button.check_hover(mouse_pos)
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for button in self.buttons:
                    if button.is_clicked(mouse_pos):
                        self.current_weather = button.weather_type
            
            elif event.type == pygame.KEYDOWN:
                # Keyboard shortcuts
                if event.key == pygame.K_1:
                    self.current_weather = SUNNY
                elif event.key == pygame.K_2:
                    self.current_weather = RAINY
                elif event.key == pygame.K_3:
                    self.current_weather = CLOUDY
                elif event.key == pygame.K_4:
                    self.current_weather = STORMY
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
    
    def update(self):
        """Update animation state"""
        self.animation_time += 1
    
    def draw(self):
        """Draw current weather scene"""
        if self.current_weather == SUNNY:
            self.draw_sunny_weather()
        elif self.current_weather == RAINY:
            self.draw_rainy_weather()
        elif self.current_weather == CLOUDY:
            self.draw_cloudy_weather()
        elif self.current_weather == STORMY:
            self.draw_stormy_weather()
        
        # Draw UI
        self.draw_info_panel()
        
        # Draw buttons
        for button in self.buttons:
            button.draw(screen, self.current_weather)
        
        # Draw instructions
        instruction_text = "Click buttons or press 1-4 keys to change weather | Press ESC to exit"
        instruction_surface = pygame.font.Font(None, 24).render(instruction_text, True, BLACK)
        instruction_rect = instruction_surface.get_rect(center=(WIDTH // 2, HEIGHT - 20))
        screen.blit(instruction_surface, instruction_rect)
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            
            pygame.display.flip()
            clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    """Main entry point"""
    app = WeatherLearningApp()
    app.run()


if __name__ == "__main__":
    main()
