import pygame

from particles import ParticleEffect
from tiles import Tile
from settings import tileSize, SCREENWIDTH
from player import Player

# level class
class Level:
    def __init__(self, levelData, surface):
        # level setup
        self.displaySurface = surface
        self.setupLevel(levelData)
        self.worldShift = 0
        self.currentX = 0

        # dust particles
        self.dustSprite = pygame.sprite.GroupSingle()
        self.playerOnGround = False

    def createJumpParticles(self, pos):
        if self.player.sprite.facingRight:
            pos -= pygame.math.Vector2(10, 5)
        else:
            pos += pygame.math.Vector2(10, -5)
        jumpParticleSprite = ParticleEffect(pos,'jump')
        self.dustSprite.add(jumpParticleSprite)

    def getPlayerOnGround(self):
        if self.player.sprite.onGround:
            self.playerOnGround = True
        else:
            self.playerOnGround = False

    def createLandingDust(self):
        if not self.playerOnGround and self.player.sprite.onGround and not self.dustSprite.sprites():
            if self.player.sprite.facingRight:
                offset = pygame.math.Vector2(10, 15)
            else:
                offset = pygame.math.Vector2(-10, 15)
            fallDustParticle = ParticleEffect(self.player.sprite.rect.midbottom - offset, 'land')
            self.dustSprite.add(fallDustParticle)

    def setupLevel(self, layout):
        self.tiles = pygame.sprite.Group()
        self.player = pygame.sprite.GroupSingle()
        for rowIndex, row in enumerate(layout):
            for colIndex, cell in enumerate(row):
                # set position (x and y coordinates)
                x = colIndex * tileSize
                y = rowIndex * tileSize

                # setup blocks
                if cell == 'X':
                    tile = Tile((x, y), tileSize)
                    self.tiles.add(tile)
                #setup player
                if cell == 'P':
                    playerSprite = Player((x, y), self.displaySurface, self.createJumpParticles)
                    self.player.add(playerSprite)

    def scrollX(self):
        player = self.player.sprite
        playerX = player.rect.centerx
        directionX = player.direction.x

        if playerX < SCREENWIDTH/4 and directionX < 0:
            self.worldShift = 6
            player.speed = 0
        elif playerX > SCREENWIDTH - (SCREENWIDTH/4) and directionX > 0:
            self.worldShift = -6
            player.speed = 0
        else:
            self.worldShift = 0
            player.speed = 6

    def horizontalMovementCollision(self):
        player = self.player.sprite

        player.rect.x += player.direction.x * player.speed

        for sprite in self.tiles.sprites():
            if sprite.rect.colliderect(player.rect):
                if player.direction.x < 0:
                    player.rect.left = sprite.rect.right
                    player.onLeft = True
                    self.currentX = player.rect.left
                elif player.direction.x > 0:
                    player.rect.right = sprite.rect.left
                    player.onRight = True
                    self.currentX = player.rect.right

        if player.onLeft and (player.rect.left < self.currentX or player.direction.x >= 0):
            player.onLeft = False
        if player.onRight and (player.rect.right > self.currentX or player.direction.x <= 0):
            player.onRight = False

    def verticalMovementCollision(self):
        player = self.player.sprite
        player.applyGravity()

        for sprite in self.tiles.sprites():
            if sprite.rect.colliderect(player.rect):
                if player.direction.y > 0:
                    player.rect.bottom = sprite.rect.top
                    player.direction.y = 0
                    player.onGround = True
                elif player.direction.y < 0:
                    player.rect.top = sprite.rect.bottom
                    player.direction.y = 0
                    player.onCeiling = True
        if player.onGround and player.direction.y < 0 or player.direction.y > 1:
            player.onGround = False
        if player.onCeiling and player.direction.y > 0:
            player.onCeiling = False

    def run(self):

        # dust particles
        self.dustSprite.update(self.worldShift)
        self.dustSprite.draw(self.displaySurface)

        # level tiles
        self.tiles.update(self.worldShift)
        self.tiles.draw(self.displaySurface)
        self.scrollX()

        # player
        self.player.update()
        self.horizontalMovementCollision()
        self.getPlayerOnGround()
        self.verticalMovementCollision()
        self.createLandingDust()
        self.player.draw(self.displaySurface)

