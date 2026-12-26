import pygame #Imports pygame module.
from sys import exit #Imports only one function from sys module.
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent #Use so that anyone else can use the images etc when running the game. 

def display_score():
    current_time = int(pygame.time.get_ticks() / 1000) - start_time #Gives time in milliseconds since pygame.init() was run. 
    score_surf = test_font.render(f"Score: {current_time}", False, (64,64,64))
    score_rect = score_surf.get_rect(center = (400, 50))
    screen.blit(score_surf,score_rect)

pygame.init() #Initializes all pygame modules, so always start program with this line.

screen = pygame.display.set_mode((800, 400)) #Creates a display surface which must be stored in a variable. The dimensions of the display are in a (width, height) format. The code ended here so we only saw the screen for a short second.
pygame.display.set_caption("Runner Game") #Creates a caption for the display surface - essentially the window's title.
test_font = pygame.font.Font(BASE_DIR / "Font" / "Pixeltype.ttf", 50) #Creates a font. Arguements in order (font type, font size)

clock = pygame.time.Clock() #Creates a clock object - essentially what keeps the game running at a certain framerate (ish).
game_active = True
start_time = 0

sky_surface = pygame.image.load(BASE_DIR / "Graphics" / "runner game sky image.png").convert() #This is a new surface, and so has its own separate graphical inputs.
ground_surface = pygame.image.load(BASE_DIR / "Graphics" / "runner game ground image.png").convert() #This regular surface follows the same (w,h) dimentions. (0,0) hides this surface.
sprite_surface = pygame.image.load(BASE_DIR / "Graphics" / "spritesheet.png").convert_alpha() #Convert_alpha() retains transparency and boost performance.

# score_surface = test_font.render("Runner Game", False, (64, 64, 64)) #Renders the text. Arguements follow the order (text info, of/off anti aliasing, colour). Im using an RGB tuple.
# score_rect = score_surface.get_rect(center = (400,50))

snail_surface = pygame.image.load(BASE_DIR / "Graphics" / "snail1.png").convert_alpha()
snail_rect = snail_surface.get_rect(midbottom = (600, 300))

player_surface = pygame.image.load(BASE_DIR / "Graphics" / "player_walk_1.png").convert_alpha()
player_rect = player_surface.get_rect(bottomright = (80, 300)) #Creates a rectangle for the player, with the focus point at the middle bottom of the image. You can now align the player with the ground easily, and introduce collisions. A sprite merges a surface and a rect. Moving any point of the rectangle will move the rest of the points so they're position is relative to each other. 
player_gravity = 0

#Event Loop
while True: #This is the main game loop, which runs until the user exits. This will also display our display surface.
    for event in pygame.event.get(): #Gets us the events.
        if event.type == pygame.QUIT: #Checks if the user has clicked the x close button on the window.
            pygame.quit() #Quits the program by uninitializing all pygame modules. However, this is the opposite of pygame.init(), so the window cant be run once pygame.quit is up. The while loop must be 'broken'.
            exit() #Exits the program and ends the while true loop to prevent error message. 
        if game_active == True:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and player_rect.bottom >= 300:
                    player_gravity = -20
            if event.type == pygame.MOUSEBUTTONDOWN and player_rect.bottom >= 300:
                if player_rect.collidepoint(event.pos): #event comes from pygame.event.get() which puts a pos attribute on the mouse events, so event.pos is the mouse's (x,y) coords in the game window, so this line checks if that click is within the player_rect.
                    player_gravity = -20 #Allows player to jump as when y decreases, the character goes up the screen. 
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                snail_rect.left = 800
                start_time = int(pygame.time.get_ticks() / 1000)

    if game_active == True:
        screen.blit(sky_surface,(0,0))#Order of images follows order of code, so what is executed first is behind the second. 
        screen.blit(ground_surface,(0,300)) #Block image transfer - allows the regular test surface to be put on the display surface. Uses coords, with 0,0 at the TOP LEFT CORNER. Width goes right, height goes down.
        # pygame.draw.rect(screen, '#c0e8ec', score_rect) #pygame.draw is telling pygame to draw something, and the rect specifies we want a rectangle shape. Border rounding, width etc are more avaiable arguements. 
        # pygame.draw.rect(screen, '#c0e8ec', score_rect, 10)
        # screen.blit(score_surface, score_rect)
        display_score()

        #Snail
        snail_rect.x -= 4
        if snail_rect.right < 0: #Right side of the snail is at 0, meaning the snail image is all gone, so the snail must be 'looped back'
            snail_rect.left = 800
        screen.blit(snail_surface, snail_rect) #The previous snails don't disappear, so without the refreshing background, the snail image 'stretches'.

        #Player
        player_gravity += 1
        player_rect.y += player_gravity
        if player_rect.bottom >= 300: #Not an actual collision check - just makes sure that the player is 'teleported' back to y = 300 when the player moves below the ground.
            player_rect.bottom = 300 #Rectangles have .x and .y components, but .bottom only have y component whilst .left for example with only have x component. Hence we don't need to clarify which coord the game needs to check. 
        screen.blit(player_surface, player_rect)

        #Game Over Function
        if snail_rect.colliderect(player_rect):
            game_active = False
    else:
        screen.fill('Pink')

    pygame.display.update() #This updates the display surface.
    clock.tick(60) #Tells the computer that this while loop must run more than 60 times /s, aka fps ceiling. Fps floor cannot be set; the code can only be optimized

