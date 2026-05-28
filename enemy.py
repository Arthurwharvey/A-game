from random import randint
import pygame
import time 
import heapq



boundary = pygame.Rect(0, 100, 800, 500) #used later for keeping enemy and player inside


class Enemy:
    def __init__(self):
        self.x = 50 * randint(0, 15)
        self.y = 50 * randint(2, 11)
        self.hitbox = pygame.Rect(self.x, self.y, 50, 50)
        self.health = 50
        self.alive = True
        self.attack = 10
        self.movenum = randint(4,6)
        print("enemey made")
        

    def enemyMove(self, playerhealthgreen, player, stones, enemy_list):
        if not self.alive:
            self.movenum = 0
            return playerhealthgreen
        
        start = self.recttogrid(self.hitbox)
        goal = self.recttogrid(player)
        path = self.astar(start, goal, stones, enemy_list)
        if len(path) > 1:
            nextsquare = path[0]
            nextx, nexty = self.gridtopixel(nextsquare)
            self.x = nextx
            self.y = nexty
            self.hitbox.x = nextx
            self.hitbox.y = nexty
            self.movenum -= 1
        elif len(path) == 1: #if it is one block away
            self.movenum = 0
            if playerhealthgreen >= 0 and self.alive: #this is like the whole attack function
                playerhealthgreen -= self.attack
        else:
            self.movenum = 0

        time.sleep(0.1) #I hate time.sleep
        return playerhealthgreen

    #this function takes things and gives thier coordinates on a grid        
    def recttogrid(self, rect):
        gridx = rect.x // 50
        gridy = rect.y // 50
        return gridx, gridy

    #this function takes coordinates of a grid and turns them into pixel values 
    def gridtopixel(self, gridpos):
        gridx, gridy = gridpos
        pixelx = gridx * 50
        pixely = gridy * 50
        return pixelx, pixely

    def heuristic(self, current, goal):
        currentx, currenty = current
        goalx, goaly = goal
        distance = abs(currentx - goalx) + abs(currenty - goaly)
        return distance

    #this function gives the distance from one object to another
    def iswalkable(self, gridpos, goal, stones, enemy_list):
        pixelx, pixely = self.gridtopixel(gridpos)
        testrect = pygame.Rect(pixelx, pixely, 50, 50)
        if not boundary.contains(testrect):
            return False
        if testrect.collidelist(stones) != -1 and gridpos != goal:
            return False
        for enemy_obj in enemy_list:
            if enemy_obj is not self and enemy_obj.alive and testrect.colliderect(enemy_obj.hitbox):
                return False
        return True
        #this function checks if a tile on a grid is clear or not 
    def getneighbors(self, gridpos, goal, stones, enemy_list):
        gridx, gridy = gridpos
        possibleneighbors = [
            (gridx - 1, gridy),
            (gridx + 1, gridy),
            (gridx, gridy - 1),
            (gridx, gridy + 1),
        ]
        goodneighbors = []
        for neighbor in possibleneighbors:
            if self.iswalkable(neighbor, goal, stones, enemy_list):
                goodneighbors.append(neighbor)
        return goodneighbors
        #this function gets the four neighbors of a object and gives the ones that are walkable
    def astar(self, start, goal, stones, enemy_list):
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
            for neighbor in self.getneighbors(current, goal, stones, enemy_list):
                newgscore = gscore[current] + 1
                if neighbor not in gscore or newgscore < gscore[neighbor]:
                    camefrom[neighbor] = current 
                    gscore[neighbor] = newgscore
                    fscore = newgscore + self.heuristic(neighbor, goal)
                    heapq.heappush(openlist, (fscore, neighbor))
        return[]
