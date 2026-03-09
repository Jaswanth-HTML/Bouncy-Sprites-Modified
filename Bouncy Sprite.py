import pygame as py
import random as rd

py.init()

# Custom event IDs for color change events
SPRITE_COLOR_CHANGE = py.USEREVENT + 1
BG_COLOR_CHANGE = py.USEREVENT + 2

# Basic colors using py.Color

# Bg Colors
BLUE = py.Color("blue")
LIGHTBLUE = py.Color("lightblue")
DARKBLUE = py.Color("darkblue")

# Sprite Colors
YELLOW = py.Color("yellow")
MAGENTA = py.Color("magenta")
ORANGE = py.Color("orange")
WHITE = py.Color("white")

# Sprite Class
class Sprite(py.sprite.Sprite):
    def __init__(self, color, height, width):
        # Call to the parent class (Sprite) constructor
        super().__init__()
        # Create sprite's surface with dimensions and color
        self.image = py.Surface([width, height])
        self.image.fill(color)
        # Get the sprite's rect
        self.rect = self.image.get_rect()
        # Set velocity with random direction
        self.velocity = [rd.choice([-1, 1]), rd.choice([-1, 1])]


    # Method to update the sprite's location
    def update(self):
        #Move the sprite by its velocity
        self.rect.move_ip(self.velocity)
        # Flag to track if the sprite hits a boundary
        boundary_hit = False
        # Check for collision with left or right boundaries
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        # Check for collision with top or bottom boundaries
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        
        # if a boundary was hit , post events to change colors
        if boundary_hit:
            py.event.post(py.event.Event(SPRITE_COLOR_CHANGE))
            py.event.post(py.event.Event(BG_COLOR_CHANGE))

    # Method to change the sprite's color
    def change_color(self):
        self.image.fill(rd.choice([YELLOW, MAGENTA, ORANGE, WHITE]))
    
# To change the bg color
def change_bg_color():
    global bg_color
    bg_color = rd.choice([BLUE, LIGHTBLUE, DARKBLUE])

# Group to hold the Sprites
all_sprites_list = py.sprite.Group()
# Instantiate the sprite
sp1 = Sprite(WHITE, 20, 30)
sp2 = Sprite(YELLOW, 20, 30)
sp3 = Sprite(MAGENTA, 20, 30)
sp4 = Sprite(ORANGE, 20, 30)
sp5 = Sprite(WHITE, 20, 30)
sp6 = Sprite(YELLOW, 20, 30)
sp7 = Sprite(MAGENTA, 20, 30)
#Position the sprite randomly
sp1.rect.x = rd.randint(0, 480)
sp1.rect.y = rd.randint(0, 370)
sp2.rect.x = rd.randint(0, 480)
sp2.rect.y = rd.randint(0, 370)
sp3.rect.x = rd.randint(0, 480)
sp3.rect.y = rd.randint(0, 370)
sp4.rect.x = rd.randint(0, 480)
sp4.rect.y = rd.randint(0, 370)
sp5.rect.x = rd.randint(0, 480)
sp5.rect.y = rd.randint(0, 370)
sp6.rect.x = rd.randint(0, 480)
sp6.rect.y = rd.randint(0, 370)
sp7.rect.x = rd.randint(0, 480)
sp7.rect.y = rd.randint(0, 370)
# Add the sprite to the group
all_sprites_list.add(sp1)
all_sprites_list.add(sp2)
all_sprites_list.add(sp3)
all_sprites_list.add(sp4)
all_sprites_list.add(sp5)
all_sprites_list.add(sp6)
all_sprites_list.add(sp7)

#Create the game window
screen = py.display.set_mode((500, 400))
#Window Title
py.display.set_caption("Bouncy Sprite")
#Bg color
bg_color = BLUE
#Apply the bg color
screen.fill(bg_color)

#Game loop control flag
exit = False
#Create a clock object
clock = py.time.Clock()

text = py.font.Font(None, 36).render("!BOUNCY!SPRITES!", True, ORANGE)
text_rect = text.get_rect(center = (400 // 2, 300 // 2 + 100))

#Main game loop
while not exit:
    # Event Handling Event
    for event in py.event.get():
        if event.type == py.QUIT:
            exit = True
        elif event.type == SPRITE_COLOR_CHANGE:
            sp1.change_color()
            sp2.change_color()
            sp3.change_color()
            sp4.change_color()
            sp5.change_color()
            sp6.change_color()
            sp7.change_color()
        elif event.type == BG_COLOR_CHANGE:
            change_bg_color()

    all_sprites_list.update()

    screen.fill(bg_color)

    all_sprites_list.draw(screen)
    py.display.flip()

    clock.tick(240)

py.quit()