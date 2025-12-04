# Paint program cus im bored
import pygame
from sys import exit
import math

class Utils():
    def __init__(self, screen):
        self.can_draw = True
        self.shapes = ["Circ", "Rect"]
        self.size_px = 5
        self.rgb = (0, 0, 0)
        self.tool = "pencil"
        self.undo_stack = []
        self.redo_stack = []
        self.screen = screen

    # Stack code
    def add_screen(self, screen):
        if not isinstance(screen, pygame.Surface):
            raise ValueError("Only Pygame Surface Screen Allowed.")
        self.undo_stack.append(screen.copy())  # Make a copy
        self.redo_stack.clear()  # Clear redo stack after new action

    def undo(self):
        if len(self.undo_stack) > 1:
            last = self.undo_stack.pop()
            self.redo_stack.append(last)
            self.screen.blit(self.undo_stack[-1], (0, 0))
        else:
            print("No screen left to undo")

    def redo(self):
        if self.redo_stack:
            redo_surface = self.redo_stack.pop()
            self.undo_stack.append(redo_surface.copy())
            self.screen.blit(redo_surface, (0, 0))
        else:
            print("No screen left to redo")

    # Encapsulation code
    @property
    def shapes(self):
        return self._shapes

    @shapes.setter
    def shapes(self, shapes):
        if "Circ" not in shapes and "Rect" not in shapes:
            raise ValueError("Invalid Shape Type")
        self._shapes = shapes

    @property
    def size_px(self):
        return self._size_px
    
    @size_px.setter
    def size_px(self, size_px):
        if not 0 < size_px < 249:
            raise ValueError("Minimum and Maximum Size is 1 and 248.")
        self._size_px = size_px

    @property
    def rgb(self):
        return self._rgb

    @rgb.setter
    def rgb(self, rgb):
        if not all(isinstance(c, int) and 0 <= c <= 255 for c in rgb):
            raise ValueError("Invalid RGB values: must be integers in range 0–255.")
        self._rgb = rgb

    @property
    def tool(self):
        return self._tool

    @tool.setter
    def tool(self, tool):
        if tool not in ["pencil", "eraser", "bucket"]:
            raise ValueError("Invalid Tool Opted: Available tools are Pencil, Eraser and Bucket.")
        self._tool = tool

    @property
    def can_draw(self):
        return self._can_draw
    
    @can_draw.setter
    def can_draw(self, can_draw):
        if not isinstance(can_draw, bool):
            raise ValueError("Invalid Syntax")
        self._can_draw = can_draw

    @property
    def screen(self):
        return self._screen

    @screen.setter
    def screen(self, screen):
        if not isinstance(screen, object):
            raise ValueError("Invalid Screen Instance")
        self._screen = screen    

    def update(self):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif pygame.mouse.get_pressed()[0]:
                if self.can_draw:
                    x, y = pygame.mouse.get_pos()
                    if y > 100:  # restricts drawing on menu bar
                        self.draw((x, y))

        # Keys
        keys = pygame.key.get_pressed()
        if keys[pygame.K_MINUS]:
            self.size_px = max(1, self.size_px - 1)
        if keys[pygame.K_EQUALS]:
            self.size_px = min(248, self.size_px + 1)
        if keys[pygame.K_LCTRL] and keys[pygame.K_z]:
                self.undo()
        if keys[pygame.K_LCTRL] and keys[pygame.K_r]:
                self.redo()
        if keys[pygame.K_1]:
                self.shapes.append(self.shapes.pop(0))

        return events

    # Shape drawing selection
    def draw(self, coords):
        if self.tool == "pencil":
            if self.shapes[0] == "Circ":
                pygame.draw.circle(self.screen, self.rgb, coords, self.size_px)
            elif self.shapes[0] == "Rect":
                pygame.draw.rect(self.screen, self.rgb, (*coords, self.size_px, self.size_px))
        elif self.tool == "eraser":
            pygame.draw.rect(self.screen, (255, 255, 255), (*coords, self.size_px, self.size_px))
        elif self.tool == "bucket":
            self.screen.fill(self.rgb)
        else:
            print("Woah!!! YOU JUST DID AN IMPOSSIBLE ERROR! [IMPOSSIBLE_ERROR_NUMBER : 1]")
        self.add_screen(self.screen)

    # All the ui handling stuff
    def handle_ui(self, font, events, peb):
        # Menu Bar
        pygame.draw.rect(self.screen, (51, 51, 51), (0, 0, 800, 100))

        # Tools Menu
        self.draw_tools(peb, font, events)

        # Shape Menu
        self.draw_shape(events)

        # Color Menu
        self.draw_color_menu(events)
        self.custom_rgb(font, events)

        # Size menu
        self.get_size(events)

        # Info Bar
        self.draw_info()

    # Long and boring code below of drawing and collision, scroll down at ur own risk

    # Function to let user know about the utils
    def draw_info(self, ):
        font = pygame.font.Font(None, 25)
        self.screen.blit(font.render(f"Tool : {self.tool}", True, (255, 255, 255)), (610, 10))
        if self.tool == "pencil":
            self.screen.blit(font.render(f"Pencil Shape : {self.shapes[0]}", True, (255, 255, 255)), (610, 30)) # rendered text
            self.screen.blit(font.render(f"Pencil Size : {self.size_px}", True, (255, 255, 255)), (610, 50))
            self.screen.blit(font.render(f"Pencil RGB : {self.rgb}", True, (255, 255, 255)), (610, 70))
        elif self.tool == "eraser":
            self.screen.blit(font.render(f"Eraser Size : {self.size_px}", True, (255, 255, 255)), (610, 30))
        elif self.tool == "bucket":
            self.screen.blit(font.render(f"Bucket color : {self.rgb}", True, (255, 255, 255)), (610, 30))
        else:
            print("HEYY!!! YOU FOUND ANOTHER IMPOSSIBLE ERROR! [IMPOSSIBLE_ERROR_NUMBER : 2]")

    # Function for quick size changes
    def get_size(self, events):
        # 1 px size
        pygame.draw.circle(self.screen, (255, 255, 255), (550, 20), 1)
        pygame.draw.circle(self.screen, (255, 255, 255), (550, 20), 10, 2)

        # 2 px size
        pygame.draw.circle(self.screen, (255, 255, 255), (580, 20), 2)
        pygame.draw.circle(self.screen, (255, 255, 255), (580, 20), 10, 2)

        # 3 px size
        pygame.draw.circle(self.screen, (255, 255, 255), (550, 50), 3)
        pygame.draw.circle(self.screen, (255, 255, 255), (550, 50), 10, 2)

        # 4 px size
        pygame.draw.circle(self.screen, (255, 255, 255), (580, 50), 4)
        pygame.draw.circle(self.screen, (255, 255, 255), (580, 50), 10, 2)

        # 5 px size
        pygame.draw.circle(self.screen, (255, 255, 255), (550, 80), 5)
        pygame.draw.circle(self.screen, (255, 255, 255), (550, 80), 10, 2)

        # 6 px size
        pygame.draw.circle(self.screen, (255, 255, 255), (580, 80), 6)
        pygame.draw.circle(self.screen, (255, 255, 255), (580, 80), 10, 2)

        # Collision TIMEE!!
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                coords = event.pos
                if self.circ_collide((coords[0] + 5, coords[1] + 5), (550, 20)):
                    self.size_px = 1
                elif self.circ_collide((coords[0] + 5, coords[1] + 5), (580, 20)):
                    self.size_px = 2
                elif self.circ_collide((coords[0] + 5, coords[1] + 5), (550, 50)):
                    self.size_px = 3
                elif self.circ_collide((coords[0] + 5, coords[1] + 5), (580, 50)):
                    self.size_px = 4
                elif self.circ_collide((coords[0] + 5, coords[1] + 5), (550, 80)):
                    self.size_px = 5
                elif self.circ_collide((coords[0] + 5, coords[1] + 5), (580, 80)):
                    self.size_px = 6

    # Draws the tool menu like eraser, pencil and bucket
    def draw_tools(self, peb, font, events):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                coords = event.pos
                # Collision
                if self.rect_collide(coords, (0, 30), (30, 30)):
                    self.tool = "pencil"
                elif self.rect_collide(coords, (40, 30), (30, 30)):
                    self.tool = "eraser"
                elif self.rect_collide(coords, (80, 30), (30, 30)):
                    self.tool = "bucket"

        # draws and blits
        pygame.draw.line(self.screen, (80, 80, 80), (120, 5), (120, 95), width=2)
        pygame.draw.line(self.screen, (80, 80, 80), (280, 5), (280, 95), width=2)
        pygame.draw.line(self.screen, (80, 80, 80), (530, 5), (530, 95), width=2)
        pygame.draw.line(self.screen, (80, 80, 80), (600, 5), (600, 95), width=2)
        pygame.draw.rect(self.screen, (80, 80, 80), (0, 30, 120, 40), 2)
        self.screen.blit(peb[0], (0, 30))
        self.screen.blit(peb[1], (40, 30))
        self.screen.blit(peb[2], (80, 30))
        self.screen.blit(font.render("Tools", True, (255, 255, 255)), (35, 8)) # rendered text

    # Draws shapes menu
    def draw_shape(self, events):
        if pygame.mouse.get_pressed():
            coords = pygame.mouse.get_pos()

        shape_rect = pygame.Rect(150, 10, 100, 80)

        pygame.draw.rect(self.screen, (80, 80, 80), shape_rect, 2, border_radius=10)

        rect = pygame.Rect(160, 20, 20, 20)
        pygame.draw.rect(self.screen, (80, 80, 80), rect)
        pygame.draw.rect(self.screen, (255, 255, 255), rect, 2)

        pygame.draw.circle(self.screen, (80, 80, 80), (200, 30), 10)
        pygame.draw.circle(self.screen, (255, 255, 255), (200, 30), 10, 2)
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.circ_collide(coords, (200, 30)): # to circle
                    self.shapes = ["Circ", "Rect"]
                if self.rect_collide(coords, (160, 20), (20, 20)): # to rectangle
                    self.shapes = ["Rect", "Circ"]

    # Color menu selection also collision 
    def draw_color_menu(self, events):

        color_map = [
            ((310, 25), (0, 0, 0)), ((340, 25), (127, 127, 127)), ((370, 25), (136, 0, 21)),
            ((400, 25), (237, 36, 28)), ((430, 25), (255, 127, 39)), ((460, 25), (255, 242, 0)),
            ((310, 75), (255, 255, 255)), ((340, 75), (0, 162, 232)), ((370, 75), (63, 72, 204)),
            ((400, 75), (185, 122, 87)), ((430, 75), (88, 19, 94)), ((460, 75), (232, 62, 245))
        ]

        for (x, y), color in color_map:
            pygame.draw.circle(self.screen, color, (x, y), 10)
            pygame.draw.circle(self.screen, (80, 80, 80), (x, y), 10, 2)

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                coords = event.pos
                for (x, y), color in color_map:
                    if self.circ_collide((coords[0] + 5, coords[1] + 5), (x, y)):
                        self.rgb = color

    # Static methods 
    @staticmethod # function for cirlce collision
    def circ_collide(coords, circ):
        return math.dist(coords, circ) <= 10

    @staticmethod # rect collision cus colliderect dont meet the requirements
    def rect_collide(coords, rect, size):
        px, py = coords
        rx, ry = rect
        rw, rh = size
        return rx <= px <= rx + rw and ry <= py <= ry + rh
    
    @staticmethod
    def get_screen():
        return pygame.display.set_mode((800, 600))

    # boring stuff for custom rgb also its not done yet
    def custom_rgb(self, font, events):

        pygame.draw.circle(self.screen, 'Red', (500, 50), 14)
        pygame.draw.circle(self.screen, 'Orange', (500, 50), 12)
        pygame.draw.circle(self.screen, 'Yellow', (500, 50), 10)
        pygame.draw.circle(self.screen, 'Green', (500, 50), 8)
        pygame.draw.circle(self.screen, 'Blue', (500, 50), 6)
        pygame.draw.circle(self.screen, 'Indigo', (500, 50), 4)
        pygame.draw.circle(self.screen, 'Violet', (500, 50), 2)

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if math.dist(event.pos, (500, 50)) <= 14:
                    self.get_rgb( font, events)

    # Most difficult function I did on this program
    def get_rgb(self, font, events):
        print("#TODO") # TODO

# Initialization
def init():
    pygame.init()
    return pygame.display.set_mode((800, 600)), pygame.time.Clock(), pygame.font.Font(None, 28)

def main():
    # Essentials
    screen, clock, font = init()
    pygame.display.set_caption("Paint")
    screen.fill('White')
    drawer = Utils(screen)
    drawer.add_screen(screen) # Base Line

    # Images
    pencil = pygame.transform.scale(pygame.image.load("pencil.png"), (40, 40))
    eraser = pygame.transform.scale(pygame.image.load("Eraser.png"), (40, 40))
    bucket = pygame.transform.scale(pygame.image.load("bucket.png"), (40, 40))
    peb = (pencil, eraser, bucket) # pencil, eraser and bucket short form lol

    # "Game" Loop
    while True:
        events = drawer.update()
        drawer.handle_ui(font, events, peb)

        pygame.display.update()
        clock.tick(60)

if __name__ == "__main__":
    main()
