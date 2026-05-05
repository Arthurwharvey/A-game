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
enemyhealth = 255 #this is the brightness of the red in the enemy
playerhealth = 255
enemyattack = 25 #this is damage
attacks = 1
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) #draw the screen
playsound = True 

def recttogrid(rect):
    gridx = rect.x // move_dist
    gridy = rect.y // move_dist
    return gridx, gridy
    #this function takes things and gives thier coordinates on a grid

def gridtopixel(gridpos):
    gridx, gridy = gridpos
    pixelx = gridx * move_dist
    pixely = gridy * move_dist
    return pixelx, pixely
    #this function takes coordinates of a grid and turns them into pixel values 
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
movenum = 5
enemymovenum = randint(4,6) #its a random number instead of five to feel more natural
turnnum = 0
goldnum = 0
menuon = False
movemode = True
attackdamage = 50 #attack damage for the play
pygame.mixer.music.load("Action (85).wav") #andrews peak moosic

player = pygame.Rect(500, 250, 50, 50)
gui = pygame.Rect(0, 600, 800, 200)
topgui = pygame.Rect(0, 0, 800, 100)
movegui = pygame.Rect(50, 650, 200, 100)
attackgui = pygame.Rect(300, 650, 200, 100)
continuegui = pygame.Rect(225, 125, 350, 150)
newgamegui = pygame.Rect(225, 325, 350, 150)
soundgui = pygame.Rect(325, 525, 150, 50)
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
#defining all the rects and texts

def enemyMove():
    global enemymovenum, playerhealth, enemyattack
    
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
        if playerhealth > 10 and enemyalive: #this is like the whole attack function
            playerhealth -= enemyattack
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
    global stones, menuon, enemy, turnnum, goldnum, movenum, enemyhealth, movemode, golds, lost, playerhealth, enemyalive, attacks #so many globals lol
    golds = []
    for _ in range(randint(3,5)):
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
    goldnum = 0
    movenum = 5
    enemyhealth = 255
    enemyalive = True
    playerhealth = 255
    attacks = 1
    lost = False
    movemode = True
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
    #these are all the things that can change and hence need updating 


    screen.fill((86, 179, 20)) #GREEEN
    playerCollide()

    for stone in stones:
        pygame.draw.rect(screen, (159, 161, 159), stone) #draw the stones
    for gold in golds:
        pygame.draw.rect(screen, (255, 215, 0), gold)#draw the golds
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
                        if movemode: #if movemode
                            if playerleft and movenum > 0:
                                player.move_ip(-move_dist, 0)
                                movenum -= 1
                        else: #if attack mode
                            if attacks >0:
                                attackboxtodraw = attackboxleft
                                attacks -= 1
                    if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                        if movemode:
                            if playerdown and movenum > 0:
                                player.move_ip(move_dist, 0)
                                movenum -= 1
                        else:
                            if attacks >0:
                                attackboxtodraw = attackboxright
                                attacks -= 1
                    if event.key == pygame.K_w or event.key == pygame.K_UP:
                        if movemode:
                            if playerup and movenum > 0:
                                player.move_ip(0, -move_dist)
                                movenum -= 1
                        else:
                            if attacks >0:
                                attackboxtodraw = attackboxup
                                attacks -= 1
                    if event.key == pygame.K_s or event.key == pygame.K_DOWN:
                        if movemode:
                            if playerright and movenum > 0:
                                player.move_ip(0, move_dist)
                                movenum -= 1
                        else:
                            if attacks >0:
                                attackboxtodraw = attackboxdown
                                attacks -= 1
            if event.type == pygame.MOUSEBUTTONDOWN and endturngui.collidepoint(event.pos): #end turn button
                if event.button == 1:
                    playerturn = False
    if not playerturn: #its enemy time
        
        if enemymovenum > 0:
            enemyMove()
        else: #reset map kinda
            playerturn = True
            movenum = 5
            enemymovenum = randint(4,6)
            turnnum += 1
            attacks = 1
        
        if playerhealth <= 10: #ur ded
            lost = True
            menuon = True
    if attackboxtodraw is not None: #yah hit em
        if attackboxtodraw.colliderect(enemy):
            if enemyhealth > 10:
                enemyhealth -= attackdamage
                attackboxtodraw = None
            else:
                enemyalive = False #yah kill him
    
    
        

    player.clamp_ip(boundary)
    enemy.clamp_ip(boundary)#pls no escape
    if enemyalive:
        pygame.draw.rect(screen, (enemyhealth, 0, 0), enemy)
    pygame.draw.rect(screen, (0, playerhealth, 0), player)
    drawGrid()
    pygame.draw.rect(screen, (0, 0, 0), topgui)
    pygame.draw.rect(screen, (0, 0, 0), gui)
    pygame.draw.rect(screen, (159, 161, 159), movegui)
    pygame.draw.rect(screen, (100, 100, 100), settingsgui)
    pygame.draw.rect(screen, (159, 161, 159), attackgui)
    pygame.draw.rect(screen, (159, 161, 159), endturngui)#gooys
    if endturngui.collidepoint(mouse_pos) and not menuon:
        pygame.draw.rect(screen, (200, 200, 200), endturngui)#highlight when hover

    if movegui.collidepoint(mouse_pos) and not menuon:
        pygame.draw.rect(screen, (200, 200, 200), movegui)
        if event.type == pygame.MOUSEBUTTONDOWN:
            attackboxtodraw = None
            movemode = True
    if attackgui.collidepoint(mouse_pos) and not menuon:
        pygame.draw.rect(screen, (200, 200, 200), attackgui)
        if event.type == pygame.MOUSEBUTTONDOWN:
            movemode = False
    if settingsgui.collidepoint(mouse_pos):
        pygame.draw.rect(screen, (200, 200, 200), settingsgui)
        if event.type == pygame.MOUSEBUTTONDOWN:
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

        pygame.draw.rect(screen, (100, 100, 100), continuegui)
        pygame.draw.rect(screen, (100, 100, 100), newgamegui)
        pygame.draw.rect(screen, (100, 100, 100), soundgui)

        if continuegui.collidepoint(mouse_pos) and not lost:
            pygame.draw.rect(screen, (200, 200, 200), continuegui)
            if event.type == pygame.MOUSEBUTTONDOWN:
                menuon = not menuon
        if newgamegui.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (200, 200, 200), newgamegui)
            if event.type == pygame.MOUSEBUTTONDOWN:
                startmap()
        if enemy.collidelist(stones)!= -1:
                    enemy = pygame.Rect(50 * randint(0, 15), 50 * randint(0, 11), 50, 50)
        
        if soundgui.collidepoint(mouse_pos):
            pygame.draw.rect(screen, (200, 200, 200), soundgui)
            if event.type == pygame.MOUSEBUTTONDOWN:
                
                if playsound: #we luv andrew moosic
                    playsound = not playsound
                    pygame.mixer.music.play(-1)
                else:
                    pygame.mixer.music.stop
                    playsound = not playsound
                            
                    
                    
                
            
        if lost:
            screen.blit(ulosttext, (325,185)) #u suck noob
        else:
            screen.blit(continuetext, (325,185)) #default
        screen.blit(newgametext, (325,385))
    
    

    pygame.display.update() #every frame

pygame.quit() #noooo dont go
