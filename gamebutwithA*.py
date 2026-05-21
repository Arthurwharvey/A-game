import pygame
from random import randint
import time 
import heapq

pygame.init()
#defining the game window
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
boundary = pygame.Rect(0, 100, 800, 500) #used later for keeping enemy and player inside
#used for checking if you can move in directions or not
playerleft = True
playerdown = True
playerright = True
playerup = True

playerturn = True 
attackboxtodraw = None
enemyhealth = 50 #this is the brightness of the red in the enemy
playerhealthinitial = 150
enemyattack = 10 #this is damage
attacksinitial = 1
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #draw the screen
playsound = False 
goldrangeinitialmin = 3
goldrangeinitialmax = 5
goldrangemin = goldrangeinitialmin
goldrangemax = goldrangeinitialmax




#imagetime
player_img = pygame.image.load("fantasy_pixel_sprites/player_knight_50.png").convert_alpha()
enemy_img = pygame.image.load("fantasy_pixel_sprites/enemy_goblin_50.png").convert_alpha()
stone_img = pygame.image.load("fantasy_pixel_sprites/stone_wall_50.png").convert_alpha()
gold_img = pygame.image.load("fantasy_pixel_sprites/gold_coin_50.png").convert_alpha()
grass_img = pygame.image.load("fantasy_pixel_sprites/grass_tile_50.png").convert_alpha()
button_hover_350_img = pygame.image.load("fantasy_pixel_sprites/button_hover_350x150.png").convert_alpha()
sound_off_img = pygame.image.load("fantasy_pixel_sprites/sound_off_50.png").convert_alpha()
button_200_img = pygame.image.load("fantasy_pixel_sprites/button_200x100.png").convert_alpha()
sound_on_img = pygame.image.load("fantasy_pixel_sprites/sound_on_50.png").convert_alpha()
button_350_img = pygame.image.load("fantasy_pixel_sprites/button_350x150.png").convert_alpha()
button_hover_200_img = pygame.image.load("fantasy_pixel_sprites/button_hover_200x100.png").convert_alpha()
end_turn_hourglass_img = pygame.image.load("fantasy_pixel_sprites/end_turn_hourglass_50.png").convert_alpha()
enemy_skull_img = pygame.image.load("fantasy_pixel_sprites/enemy_skull_50.png").convert_alpha()
attack_slash_25_img = pygame.image.load("fantasy_pixel_sprites/attack_slash_25.png").convert_alpha()
top_panel_img = pygame.image.load("fantasy_pixel_sprites/top_panel_800x100.png").convert_alpha()
bottom_panel_img = pygame.image.load("fantasy_pixel_sprites/bottom_panel_800x200.png").convert_alpha()
sound_button_img = pygame.image.load("fantasy_pixel_sprites/sound_button_150x50.png").convert_alpha()
sound_button_hover_img = pygame.image.load("fantasy_pixel_sprites/sound_button_hover_150x50.png").convert_alpha()
move_boot_img = pygame.image.load("fantasy_pixel_sprites/move_boot_50.png").convert_alpha()
attack_slash_50_img = pygame.image.load("fantasy_pixel_sprites/attack_slash_50.png").convert_alpha()
health_heart_img = pygame.image.load("fantasy_pixel_sprites/health_heart_50.png").convert_alpha()
attack_sword_img = pygame.image.load("fantasy_pixel_sprites/attack_sword_50.png").convert_alpha()
settings_button_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/settings_button_50.png").convert_alpha()
settings_button_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/settings_button_highlight_50.png").convert_alpha()
settings_panel_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/settings_panel_350x150.png").convert_alpha()
settings_panel_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/settings_panel_highlight_350x150.png").convert_alpha()
shop_armor_shield_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_armor_shield_50.png").convert_alpha()
shop_attack_sword_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_attack_sword_50.png").convert_alpha()
shop_extra_attack_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_extra_attack_50.png").convert_alpha()
shop_fire_power_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_fire_power_50.png").convert_alpha()
shop_gold_bonus_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_gold_bonus_50.png").convert_alpha()
shop_healing_potion_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_healing_potion_50.png").convert_alpha()
shop_health_heart_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_health_heart_50.png").convert_alpha()
shop_magic_crystal_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_magic_crystal_50.png").convert_alpha()
shop_move_boots_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_move_boots_50.png").convert_alpha()
shop_panel_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_panel_698x398.png").convert_alpha()
shop_panel_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_panel_highlight_698x398.png").convert_alpha()
shop_spell_scroll_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_spell_scroll_50.png").convert_alpha()
shop_stall_empty_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_stall_empty_100x150.png").convert_alpha()
shop_stall_empty_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/shop_stall_empty_highlight_100x150.png").convert_alpha()
stall1_move_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall1_move_upgrade_100x150.png").convert_alpha()
stall1_move_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall1_move_upgrade_highlight_100x150.png").convert_alpha()
stall2_attack_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall2_attack_upgrade_100x150.png").convert_alpha()
stall2_attack_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall2_attack_upgrade_highlight_100x150.png").convert_alpha()
stall3_health_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall3_health_upgrade_100x150.png").convert_alpha()
stall3_health_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall3_health_upgrade_highlight_100x150.png").convert_alpha()
stall4_extra_attack_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall4_extra_attack_upgrade_100x150.png").convert_alpha()
stall4_extra_attack_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall4_extra_attack_upgrade_highlight_100x150.png").convert_alpha()
stall5_armor_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall5_armor_upgrade_100x150.png").convert_alpha()
stall5_armor_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall5_armor_upgrade_highlight_100x150.png").convert_alpha()
stall6_gold_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall6_gold_upgrade_100x150.png").convert_alpha()
stall6_gold_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall6_gold_upgrade_highlight_100x150.png").convert_alpha()
stall7_potion_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall7_potion_upgrade_100x150.png").convert_alpha()
stall7_potion_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall7_potion_upgrade_highlight_100x150.png").convert_alpha()
stall8_magic_upgrade_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall8_magic_upgrade_100x150.png").convert_alpha()
stall8_magic_upgrade_highlight_img = pygame.image.load("fantasy_pixel_sprites_shop_assets/stall8_magic_upgrade_highlight_100x150.png").convert_alpha()

#this function takes things and gives thier coordinates on a grid
def recttogrid(rect):
    gridx = rect.x // move_dist
    gridy = rect.y // move_dist
    return gridx, gridy

#this function takes coordinates of a grid and turns them into pixel values 
def gridtopixel(gridpos):
    gridx, gridy = gridpos
    pixelx = gridx * move_dist
    pixely = gridy * move_dist
    return pixelx, pixely

def heuristic(current, goal):
    currentx, currenty = current
    goalx, goaly = goal
    distance = abs(currentx - goalx) + abs(currenty - goaly)
    return distance

#this function gives the distance from one object to another
def iswalkable(gridpos, goal):
    pixelx, pixely = gridtopixel(gridpos)
    testrect = pygame.Rect(pixelx, pixely, 50, 50)
    if not boundary.contains(testrect):
        return False
    if testrect.collidelist(stones) != -1 and gridpos != goal:
        return False
    return True
    #this function checks if a tile on a grid is clear or not 
def getneighbors(gridpos, goal):
    gridx, gridy = gridpos
    possibleneighbors = [
        (gridx - 1, gridy),
        (gridx + 1, gridy),
        (gridx, gridy - 1),
        (gridx, gridy + 1),
    ]
    goodneighbors = []
    for neighbor in possibleneighbors:
        if iswalkable(neighbor, goal):
            goodneighbors.append(neighbor)
    return goodneighbors
    #this function gets the four neighbors of a object and gives the ones that are walkable
def astar(start, goal):
    openlist = []
    heapq.heappush(openlist, (0, start))

    camefrom = {}

    gscore = {}
    gscore[start] = 0
    while len(openlist) > 0:
        current = heapq.heappop(openlist)[1]
        if current == goal:
            path = []
            while current in camefrom:
                path.append(current)
                current = camefrom[current]
            path.reverse()
            return path
        for neighbor in getneighbors(current, goal):
            newgscore = gscore[current] + 1
            if neighbor not in gscore or newgscore < gscore[neighbor]:
                camefrom[neighbor] = current 
                gscore[neighbor] = newgscore
                fscore = newgscore + heuristic(neighbor, goal)
                heapq.heappush(openlist, (fscore, neighbor))
    return[]
    #this is the a* algorithm brain
def drawGrid():
    blockSize = 50
    for x in range(0, SCREEN_WIDTH, blockSize):
        for y in range(0, SCREEN_HEIGHT, blockSize):
            rect = pygame.Rect(x, y, blockSize, blockSize)
            pygame.draw.rect(screen, (0,0,0), rect, 1)
    #this draws the grid overtop of everything

move_dist = 50
movenuminitial = 5
enemymovenum = randint(4,6) #its a random number instead of five to feel more natural
turnnum = 0
goldnum = 110
menuon = False
movemode = True
attackdamageinital = 10 #attack damage for the play
pygame.mixer.music.load("Action (85).wav") #andrews peak moosic
pygame.mixer.music.play(-1)
movenum = movenuminitial
playerhealthgreen = playerhealthinitial
playerhealthred = playerhealthinitial
attacks = attacksinitial

player = pygame.Rect(500, 250, 50, 50)
gui = pygame.Rect(0, 600, 800, 200)
topgui = pygame.Rect(0, 0, 800, 100)
movegui = pygame.Rect(50, 650, 200, 100)
attackgui = pygame.Rect(300, 650, 200, 100)
continuegui = pygame.Rect(225, 125, 350, 150)
newgamegui = pygame.Rect(225, 325, 350, 150)
soundgui = pygame.Rect(325, 525, 150, 50)
soundsymbol = pygame.Rect(375, 525, 150, 50)
endturngui = pygame.Rect(550, 650, 200, 100)
font = pygame.font.Font('freesansbold.ttf', 32)
movetext = font.render('Move:', True, (0,0,0))
movenumdisplay = font.render(str(movenum), True, (255,0,0))
attacktext = font.render('Attacks:', True, (0,0,0))
continuetext = font.render('Continue', True, (0,0,0))
ulosttext = font.render('You Lost!', True, (0,0,0))
newgametext = font.render('New Game', True, (0,0,0))
endturntext = font.render('End Turn', True, (0,0,0))
turntext = font.render('Turn:', True, (255,255,255))
turnnumdisplay = font.render(str(turnnum), True, (255,0,0))
attacknumdisplay = font.render(str(attacks), True, (255,0,0))
goldtext = font.render('Gold:', True, (255,255,255))
goldnumdisplay = font.render(str(goldnum), True, (255,0,0))
settingsgui = pygame.Rect(675, 25, 50, 50)
enemy = pygame.Rect(50 * randint(0, 15), 50 * randint(0, 11), 50, 50)
shop = pygame.Rect(51, 151, 698, 398)
upgradedmovenum = movenum
upgradedattacks = attacks

stall1cost = 5
stall2cost = 5
stall3cost = 5
stall4cost = 5

stall5cost = 5
stall6cost = 5
stall7cost = 5
stall8cost = 5

stall1 = pygame.Rect(125, 175, 100, 150)
stall2 = pygame.Rect(275, 175, 100, 150)
stall3 = pygame.Rect(425, 175, 100, 150)
stall4 = pygame.Rect(575, 175, 100, 150)

stall5 = pygame.Rect(125, 375, 100, 150)
stall6 = pygame.Rect(275, 375, 100, 150)
stall7 = pygame.Rect(425, 375, 100, 150)
stall8 = pygame.Rect(575, 375, 100, 150)

stall1more = pygame.Rect(250, 175, 150, 150)
stall2more = pygame.Rect(400, 175, 150, 150)
stall3more = pygame.Rect(550, 175, 150, 150)
stall4more = pygame.Rect(400, 175, 150, 150)

stall5more = pygame.Rect(250, 375, 150, 150)
stall6more = pygame.Rect(400, 375, 150, 150)
stall7more = pygame.Rect(550, 375, 150, 150)
stall8more = pygame.Rect(400, 375, 150, 150)

stall1text = font.render("+1 move", True, (255,0,0))
stall1costdisplay = font.render("cost " + str(stall1cost), True, (255,0,0))
stall2text = font.render("+1 damage", True, (255,0,0))
stall2costdisplay = font.render("cost " + str(stall2cost), True, (255,0,0))
stall3text = font.render("+10 health", True, (255,0,0))
stall3costdisplay = font.render("cost " + str(stall3cost), True, (255,0,0))
stall4text = font.render("+1 attacks", True, (255,0,0))
stall4costdisplay = font.render("cost " + str(stall4cost), True, (255,0,0))

stall5text = font.render("placehold", True, (255,0,0))
stall5costdisplay = font.render("cost " + str(stall5cost), True, (255,0,0))
stall6text = font.render("+2 gold", True, (255,0,0))
stall6costdisplay = font.render("cost " + str(stall6cost), True, (255,0,0))
stall7text = font.render("placehold", True, (255,0,0))
stall7costdisplay = font.render("cost " + str(stall7cost), True, (255,0,0))
stall8text = font.render("placehold", True, (255,0,0))
stall8costdisplay = font.render("cost " + str(stall8cost), True, (255,0,0))

#defining all the rects and texts

def enemyMove():
    global enemymovenum, playerhealthgreen, enemyattack
    
    start = recttogrid(enemy)
    goal = recttogrid(player)
    path = astar(start, goal)
    if len(path) > 1:
        nextsquare = path[0]
        nextx, nexty = gridtopixel(nextsquare)
        enemy.x = nextx
        enemy.y = nexty
        enemymovenum -= 1
    elif len(path) == 1: #if it is one block away
        enemymovenum = 0
        if playerhealthgreen >= 0 and enemyalive: #this is like the whole attack function
            playerhealthgreen -= enemyattack
    else:
        enemymovenum = 0

    time.sleep(0.1) #I hate time.sleep
    
def playerCollide():
    global playerleft, playerdown, playerright, playerup, enemyalive
    player.move_ip(-move_dist, 0) #the way this works is it moves it forwards, and then it checks the stuff and then it moves it back
    if not boundary.contains(player) or (enemyalive and player.colliderect(enemy)) or player.collidelist(stones)!= -1: #if it is in boundry, the enemy exists, and the enemy is not there, and it isnt hitting a stone, it can move
        playerleft = False
    else:
        playerleft = True
    player.move_ip(move_dist, 0)

    player.move_ip(move_dist, 0)
    if not boundary.contains(player) or (enemyalive and player.colliderect(enemy)) or player.collidelist(stones)!= -1:
        playerdown = False
    else:
        playerdown = True
    player.move_ip(-move_dist, 0)

    player.move_ip(0, -move_dist)
    if not boundary.contains(player) or (enemyalive and player.colliderect(enemy)) or player.collidelist(stones)!= -1:
        playerup = False
    else:
        playerup = True
    player.move_ip(0, move_dist)

    player.move_ip(0, move_dist)
    if not boundary.contains(player) or (enemyalive and player.colliderect(enemy)) or player.collidelist(stones)!= -1:
        playerright = False
    else:
        playerright = True
    player.move_ip(0, -move_dist)






def startmap(): #this is for like new game, and also the start
    global stones, menuon, enemy, turnnum, goldnum, movenum 
    global enemyhealth, movemode, golds, lost, playerhealth, enemyalive, attacks 
    global shopmode, attacksinitial, playerhealthinitial, movenuminital, goldrangemin
    global goldrangeinitialmin, goldrangemax, goldranginitialmax, attackdamage 
    global upgradedmovenum, upgradedattacks, playerhealthgreen, playerhealthred #so many globals lol
    goldrangemin = goldrangeinitialmin 
    goldrangemax = goldrangeinitialmax
    golds = []
    for _ in range(randint(goldrangemin,goldrangemax)):
        x = 50 * randint(0, 15)
        y = 50 * randint(0, 11)
        golds.append(pygame.Rect(x, y, 50, 50))
        #make them golds


    stones = []
    for _ in range(randint(30,50)):
        stone = pygame.Rect(50 * randint(0, 15), 50 * randint(2, 11), 50, 50)
        while stone.colliderect(player): #make them stones
            stone = pygame.Rect(50 * randint(0, 15), 50 * randint(2, 11), 50, 50)
        stones.append(stone) #if the stones hit players then no good
    for gold in golds[:]:
        if gold.collidelist(stones) != -1:
            golds.remove(gold)
            x = 50 * randint(0, 15)
            y = 50 * randint(0, 11)
            golds.append(pygame.Rect(x, y, 50, 50))
            #if the golds hit the stones then no good

    
    menuon = False
    enemy = pygame.Rect(50 * randint(0, 15), 50 * randint(0, 11), 50, 50)
    while enemy.collidelist(stones) != -1 or enemy.colliderect(player):
        enemy = pygame.Rect(50 * randint(0, 15), 50 * randint(2, 11), 50, 50) #if enemy is in bad place then move it
    turnnum = 0
    goldnum = 110
    movenum = movenuminitial
    enemyhealth = 50
    enemyalive = True
    playerhealthred = playerhealthinitial
    playerhealthgreen = playerhealthinitial
    attacks = attacksinitial
    attackdamage = attackdamageinital
    lost = False
    movemode = True
    shopmode = False
    upgradedattacks = attacksinitial
    upgradedmovenum = movenuminitial
    #all the variables and booleans that can change
startmap()

run = True

    
    

while run: #its the main function thingy
    
    movenumdisplay = font.render(str(movenum), True, (255,0,0))
    turnnumdisplay = font.render(str(turnnum), True, (255,0,0))
    attacknumdisplay = font.render(str(attacks), True, (255,0,0))
    goldnumdisplay = font.render(str(goldnum), True, (255,0,0))
    mouse_pos = pygame.mouse.get_pos()
    attackboxright = pygame.Rect(player.x + 37.5, player.y +12.5, 25, 25)
    attackboxup = pygame.Rect(player.x +12.5, player.y -12.5, 25, 25)
    attackboxdown = pygame.Rect(player.x + 12.5, player.y + 37.5, 25, 25)
    attackboxleft = pygame.Rect(player.x -12.5, player.y +12.5, 25, 25)
    enemyhealthtotal = pygame.Rect(enemy.x, enemy.y, 50, 5)
    enemyhealthleft = pygame.Rect(enemy.x, enemy.y, enemyhealth, 5)
    playerhealthtotal = pygame.Rect(400, 40, playerhealthred, 25)
    playerhealthleft = pygame.Rect(400, 40, playerhealthgreen, 25)
    

    stall1cost = 5
    stall2cost = 5
    stall3cost = 5
    stall4cost = 5

    stall5cost = 5
    stall6cost = 5
    stall7cost = 5
    stall8cost = 5

    
    #these are all the things that can change and hence need updating 


    for x in range(0, SCREEN_WIDTH, 50):
        for y in range(100, 600, 50):
            screen.blit(grass_img, (x, y)) #GREEEN
    playerCollide()

    for stone in stones:
        screen.blit(stone_img, stone) #draw the stones
    for gold in golds:
        screen.blit(gold_img, gold)#draw the golds
    goldhit = player.collidelist(golds) #do gold brain
    if goldhit != -1:
        goldnum += 1
        golds.pop(goldhit)
    

    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:
            run = False
        if playerturn and not menuon:  #player move and attack and other stuff stuff
            if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a or event.key == pygame.K_LEFT: #works with both wasd and arrows
                        if movemode:
                            player.move_ip(-move_dist, 0)

                            if enemyalive and player.colliderect(enemy):
                                player.move_ip(move_dist, 0)
                                if attacks > 0:
                                    attackboxtodraw = attackboxleft
                                    attacks -= 1

                            elif not boundary.contains(player) or player.collidelist(stones) != -1:
                                player.move_ip(move_dist, 0)

                            elif movenum > 0:
                                movenum -= 1

                            else:
                                player.move_ip(move_dist, 0)

                    if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        if movemode:
                            player.move_ip(move_dist, 0)

                            if enemyalive and player.colliderect(enemy):
                                player.move_ip(-move_dist, 0)
                                if attacks > 0:
                                    attackboxtodraw = attackboxright
                                    attacks -= 1

                            elif not boundary.contains(player) or player.collidelist(stones) != -1:
                                player.move_ip(-move_dist, 0)

                            elif movenum > 0:
                                movenum -= 1

                            else:
                                player.move_ip(-move_dist, 0)

                    if event.key == pygame.K_w or event.key == pygame.K_UP:
                        if movemode:
                            player.move_ip(0, -move_dist)

                            if enemyalive and player.colliderect(enemy):
                                player.move_ip(0, move_dist)
                                if attacks > 0:
                                    attackboxtodraw = attackboxup
                                    attacks -= 1

                            elif not boundary.contains(player) or player.collidelist(stones) != -1:
                                player.move_ip(0, move_dist)

                            elif movenum > 0:
                                movenum -= 1

                            else:
                                player.move_ip(0, move_dist)
                        else:
                            if attacks >0:
                                attackboxtodraw = attackboxup
                                attacks -= 1
                    if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        if movemode:
                            player.move_ip(0, move_dist)

                            if enemyalive and player.colliderect(enemy):
                                player.move_ip(0, -move_dist)
                                if attacks > 0:
                                    attackboxtodraw = attackboxdown
                                    attacks -= 1

                            elif not boundary.contains(player) or player.collidelist(stones) != -1:
                                player.move_ip(0, -move_dist)

                            elif movenum > 0:
                                movenum -= 1

                            else:
                                player.move_ip(0, -move_dist)
                        else:
                            if attacks >0:
                                attackboxtodraw = attackboxdown
                                attacks -= 1
                    if event.key == pygame.K_m:
                        shopmode = not shopmode 
                        time.sleep(0.2)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and endturngui.collidepoint(event.pos):
                    playerturn = False
            

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    playerturn = False

    if playerturn and movenum <= 0 and attacks <= 0:
        playerturn = False

    

    if not playerturn: #its enemy time
        
        if enemymovenum > 0:
            enemyMove()
        else: #reset map kinda
            playerturn = True
            movenum = upgradedmovenum
            enemymovenum = randint(4,6)
            turnnum += 1
            attacks = upgradedattacks
        
        if playerhealthgreen <= 10: #ur ded
            lost = True
            menuon = True
    if attackboxtodraw is not None: #yah hit em
        if attackboxtodraw.colliderect(enemy):
            if enemyhealth >= 20:
                enemyhealth -= attackdamage
                attackboxtodraw = None
            else:
                enemyalive = False #yah kill him
    
    
        

    player.clamp_ip(boundary)
    enemy.clamp_ip(boundary)#pls no escape
    if enemyalive:
        screen.blit(enemy_img, enemy)
        pygame.draw.rect(screen, (255, 0, 0), enemyhealthtotal)
        pygame.draw.rect(screen, (0, 255, 0), enemyhealthleft)
    screen.blit(player_img, player)
    drawGrid()
    screen.blit(top_panel_img, topgui)
    screen.blit(bottom_panel_img, gui)
    screen.blit(button_200_img, movegui)
    screen.blit(settings_button_img, settingsgui)
    pygame.draw.rect(screen, (255, 0, 0), playerhealthtotal)
    pygame.draw.rect(screen, (0, 255, 0), playerhealthleft)
    screen.blit(button_200_img, attackgui)
    screen.blit(button_200_img, endturngui) #gooys
    if shopmode:
        screen.blit(shop_panel_img, shop)
        screen.blit(stall1_move_upgrade_img, stall1)
        screen.blit(stall2_attack_upgrade_img, stall2)
        screen.blit(stall3_health_upgrade_img, stall3)
        screen.blit(stall4_extra_attack_upgrade_img, stall4)

        screen.blit(stall5_armor_upgrade_img, stall5)
        screen.blit(stall6_gold_upgrade_img, stall6)
        screen.blit(stall7_potion_upgrade_img, stall7)
        screen.blit(stall8_magic_upgrade_img, stall8)

        if stall1.collidepoint(mouse_pos):
            screen.blit(stall1_move_upgrade_highlight_img, stall1)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall1more)
            screen.blit(stall1text, (260,250))
            screen.blit(stall1costdisplay, (260,200))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall1cost:
                goldnum -= stall1cost
                time.sleep(0.2)
                upgradedmovenum += 1
        if stall2.collidepoint(mouse_pos):
            screen.blit(stall2_attack_upgrade_highlight_img, stall2)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall2more)
            screen.blit(stall2text, (410,250))
            screen.blit(stall2costdisplay, (410,200))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall2cost:
                goldnum -= stall2cost
                time.sleep(0.2)
                attackdamage += 1
        if stall3.collidepoint(mouse_pos):
            screen.blit(stall3_health_upgrade_highlight_img, stall3)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall3more)
            screen.blit(stall3text, (560,250))
            screen.blit(stall3costdisplay, (560,200))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall3cost:
                goldnum -= stall3cost
                time.sleep(0.2)
                playerhealthgreen += 10
                playerhealthred += 10
                
        if stall4.collidepoint(mouse_pos):
            screen.blit(stall4_extra_attack_upgrade_highlight_img, stall4)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall4more)
            screen.blit(stall4text, (410,250))
            screen.blit(stall4costdisplay, (410,200))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall4cost:
                goldnum -= stall4cost
                time.sleep(0.2)
                upgradedattacks += 1 

        if stall5.collidepoint(mouse_pos):
            screen.blit(stall5_armor_upgrade_highlight_img, stall5)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall5more)
            screen.blit(stall5text, (260,450))
            screen.blit(stall5costdisplay, (260,400))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall5cost:
                goldnum -= stall5cost
                time.sleep(0.2)
        if stall6.collidepoint(mouse_pos):
            screen.blit(stall6_gold_upgrade_highlight_img, stall6)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall6more)
            screen.blit(stall6text, (410,450))
            screen.blit(stall6costdisplay, (410,400))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall6cost:
                goldnum -= stall6cost
                time.sleep(0.2)
        if stall7.collidepoint(mouse_pos):
            screen.blit(stall7_potion_upgrade_highlight_img, stall7)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall7more)
            screen.blit(stall7text, (560,450))
            screen.blit(stall7costdisplay, (560,400))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall7cost:
                goldnum -= stall7cost
                time.sleep(0.2)
        if stall8.collidepoint(mouse_pos):
            screen.blit(stall8_magic_upgrade_highlight_img, stall8)#highlight when hover
            pygame.draw.rect(screen, (148, 100, 3), stall8more)
            screen.blit(stall8text, (410,450))
            screen.blit(stall8costdisplay, (410,400))
            if event.type == pygame.MOUSEBUTTONDOWN and goldnum >= stall8cost:
                goldnum -= stall8cost
                time.sleep(0.2)

    if endturngui.collidepoint(mouse_pos) and not menuon:
        screen.blit(button_hover_200_img, endturngui)#highlight when hover

    if movegui.collidepoint(mouse_pos) and not menuon:
        screen.blit(button_hover_200_img, movegui)
        if event.type == pygame.MOUSEBUTTONDOWN:
            attackboxtodraw = None
            movemode = True
    if attackgui.collidepoint(mouse_pos) and not menuon:
        screen.blit(button_hover_200_img, attackgui)
        if event.type == pygame.MOUSEBUTTONDOWN:
            movemode = False
    if settingsgui.collidepoint(mouse_pos):
        screen.blit(settings_button_highlight_img, settingsgui)
        if event.type == pygame.MOUSEBUTTONDOWN and not lost:
            menuon = not menuon
            time.sleep(.25) #I hate time.sleep

            

    screen.blit(movetext, (75,685))
    screen.blit(movenumdisplay, (195,689))
    screen.blit(attacktext, (325,685))
    screen.blit(endturntext, (580,685))
    screen.blit(turntext, (25,35))
    screen.blit(turnnumdisplay, (125,35))
    screen.blit(attacknumdisplay, (470,686))
    screen.blit(goldtext, (225,35))
    screen.blit(goldnumdisplay, (325,35))

    #texting like u got a new phone
    if menuon: #pause

        screen.blit(button_350_img, continuegui)
        screen.blit(button_350_img, newgamegui)
        screen.blit(sound_button_img, soundgui)
        if playsound:
            screen.blit(sound_on_img, soundsymbol)
        else:
            screen.blit(sound_off_img, soundsymbol)

        if continuegui.collidepoint(mouse_pos) and not lost:
            screen.blit(button_hover_350_img, continuegui)
            if event.type == pygame.MOUSEBUTTONDOWN:
                menuon = not menuon
        if newgamegui.collidepoint(mouse_pos):
            screen.blit(button_hover_350_img, newgamegui)
            if event.type == pygame.MOUSEBUTTONDOWN:
                startmap()
        if enemy.collidelist(stones)!= -1:
                    enemy = pygame.Rect(50 * randint(0, 15), 50 * randint(0, 11), 50, 50)
        
        if soundgui.collidepoint(mouse_pos):
            screen.blit(sound_button_hover_img, soundgui)
            if playsound:
                screen.blit(sound_on_img, soundsymbol)
            else:
                screen.blit(sound_off_img, soundsymbol)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if playsound:
                    pygame.mixer.music.stop()
                    playsound = False
                else: #we luv andrew moosic
                    pygame.mixer.music.play(-1)
                    playsound = True
                time.sleep(.25)
                            
                    
                    
                
            
        if lost:
            screen.blit(ulosttext, (325,185)) #u suck noob
        else:
            screen.blit(continuetext, (325,185)) #default
        screen.blit(newgametext, (325,385))
    
    

    pygame.display.update() #every frame

pygame.quit() #noooo dont go
