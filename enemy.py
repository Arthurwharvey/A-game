class Enemy:
    def __init__(self):
        self.x = 50 * randint(0, 15)
        self.y = 50 * randint(2, 11)
        self.image = pygame.Rect(self.x * 50, self.y * 50, 50, 50)
        self.health = 50
        self.alive = True
        self.attack = 10
        print("enemey made")
    def attack(self,player):
        pass
    def pursue(self,player):
        pass