import pygame
import random

#initialize pygame
pygame.init()

#custom event IDs for colour change events
SPRITE_COLOUR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOUR_CHANGE_EVENT = pygame.USEREVENT + 2

#define basic colours using pygame.colour
#background colours
BLUE = pygame.Colour('blue')
LIGHTBLUE = pygame.Colour('lightblue')
DARKBLUE = pygame.Colour('darkblue')

#sprite colours
YELLOW = pygame.Colour('yellow')
MEGENTA = pygame.Colour('megenta')
PINK = pygame.Colour('pink')
WHITE = pygame.Colour('white')

#sprite class representing the moving object
class Sprite(pygame.sprite.Sprite):

    #constructor method
    def __init__(self, colour, height, width):
        #call to the parent class
        super().__init__()
        #create the sprites surface with diementions and colour
        self.image = pygame.Surface([width, height])
        self.image.fill(colour)
        #get the sprites rect defining its position and size
        self.rect = self.image.get_rect()
        #set initial velocity with random direction
        self.velocity = [random.choice([-1, 1]), random.choice([-1, 1])]

    #method to update the sprites position
    def update(self):
        #move the sprite by its velocity
        self.rect.move_ip(self.velocity)
        #flag to track if the sprites a boundary
        boundary_hit = False
        #checkfor collision with left or right boundaries and reverse dierection
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        #check for collision with top or bottom boundaries and reverse direction 
        if self.rect.top <= 0 or self.rect.bottom >=400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True

        #if a boundary was hit post events to change colours
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOUR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOUR_CHANGE_EVENT))

    # Method to change the sprite's color
    def change_color(self):
        self.image.fill(random.choice([YELLOW, MEGENTA, PINK, WHITE]))    

# Function to change the background color
def change_background_color():
  global bg_color
  bg_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])


# Create a group to hold the sprite
all_sprites_list = pygame.sprite.Group()
# Instantiate the sprite
sp1 = Sprite(WHITE, 20, 30)
# Randomly position the sprite
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
# Add the sprite to the group
all_sprites_list.add(sp1)

# Create the game window
screen = pygame.display.set_mode((500, 400))
# Set the window title
pygame.display.set_caption("Boundary Sprite")
# Set the initial background color
bg_color = BLUE
# Apply the background color
screen.fill(bg_color)

# Game loop control flag
exit = False
# Create a clock object to control frame rate
clock = pygame.time.Clock()

# Main game loop
while not exit:
  # Event handling loop
  for event in pygame.event.get():
    # If the window's close button is clicked, exit the game
    if event.type == pygame.QUIT:
      exit = True
    # If the sprite color change event is triggered, change the sprite's color
    elif event.type == SPRITE_COLOUR_CHANGE_EVENT:
      sp1.change_color()
    # If the background color change event is triggered, change the background color
    elif event.type == BACKGROUND_COLOUR_CHANGE_EVENT:
      change_background_color()

  # Update all sprites
  all_sprites_list.update()
  # Fill the screen with the current background color
  screen.fill(bg_color)
  # Draw all sprites to the screen
  all_sprites_list.draw(screen)

  # Refresh the display
  pygame.display.flip()
  # Limit the frame rate to 240 fps
  clock.tick(240)

# Uninitialize all pygame modules and close the window
pygame.quit()
