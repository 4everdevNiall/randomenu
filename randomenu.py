import pygame
import random



pygame.init()
clock = pygame.time.Clock()




menuscreen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Randomenu by Niall")
sfont = pygame.font.SysFont("Trebuchet MS", 15)
mfont  = pygame.font.SysFont("Trebuchet MS", 42)
lfont = pygame.font.SysFont("Trebuchet MS", 52)
xlfont = pygame.font.SysFont("Trebuchet MS", 92)
menutitle = lfont.render("RANDOMENU", True, (20, 20, 20))
submenutitle = sfont.render("A random menu by Niall", True, (20, 20, 20))
diceroll = mfont.render("1. Dice roll", True, (20, 20, 20))
eightball = mfont.render("2. Speak to the 8 Ball", True, (20, 20 ,20))
randnum = mfont.render("3. Get a random number", True, (20, 20, 20))
tools = sfont.render("Controls - 1, 2, 3, 4", True, (20, 20, 20))
eightballlist = ["It is certain", "Yes definitely", "You may rely on it", "Ask again later", "Cannot predict it now", "Concerntrate. Ask again", "Don't count on it", "Very doubtful", "My reply is no"]
state = "menu"




running = True
while running:
    
    menuscreen.fill((57, 255, 20))
    
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if state == "menu":
                if event.key == pygame.K_1:
                    dicegen = random.randint(1, 6)
                    state = "dice"
                if event.key == pygame.K_2:
                    ballresult = random.choice(eightballlist)
                    state = "eightball"
                if event.key == pygame.K_3:
                    randomresult = random.randint(1, 999999)
                    state = "random"
                if event.key == pygame.K_4:
                    state == "menu"
            if state == "dice":
                if event.key == pygame.K_4:
                    state = "menu"
            if state == "eightball":
                if event.key == pygame.K_4:
                    state = "menu"
            if state == "random":
                if event.key == pygame.K_4:
                    state = "menu"
 

    if state == "menu":
        menuscreen.blit(menutitle, (239, 60))
        menuscreen.blit(submenutitle, (320, 130))
        menuscreen.blit(diceroll, (80, 260))
        menuscreen.blit(eightball, (80, 390))
        menuscreen.blit(randnum, (80, 520))
        menuscreen.blit(tools, (620, 700))


    elif state == "dice":
        dicemsg = xlfont.render(f"You rolled... {dicegen}", True, (20, 20, 20))
        rtrnmsg = sfont.render("4 - Return to menu", True, (20, 20, 20))
        menuscreen.blit(dicemsg, (100, 300))
        menuscreen.blit(rtrnmsg, (80, 750))

    elif state == "eightball":
        eightballmsg = xlfont.render(ballresult, True, (20, 20, 20))
        rtrnmsg = sfont.render("4 - Return to menu", True, (20, 20, 20))
        menuscreen.blit(eightballmsg, (180, 300))
        menuscreen.blit(rtrnmsg, (80, 750))

    elif state == "random":
        randommsg = xlfont.render(f" {randomresult}", True, (20, 20, 20))
        rtrnmsg = sfont.render("4 - Return to menu", True, (20, 20, 20))
        menuscreen.blit(randommsg, (180, 300))
        menuscreen.blit(rtrnmsg, (80, 750))




    pygame.display.flip()
    clock.tick(60)

pygame.quit()