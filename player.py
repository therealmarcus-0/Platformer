import pygame
from support import importFolder

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, surface, createJumpParticles):
        super().__init__()
        #player animations
        self.importCharacterAssets()
        self.frameIndex = 0
        self.animationSpeed = 0.15
        self.image = self.animations['idle'][self.frameIndex]
        self.rect = self.image.get_rect(topleft = pos)

        #dust particles
        self.importDustRunParticles()
        self.dustFrameIndex = 0
        self.dustAnimationSpeed = 0.15
        self.displaySurface = surface
        self.createJumpParticles = createJumpParticles

        # player movement
        self.direction = pygame.math.Vector2(0, 0)
        self.speed = 6
        self.gravity = 0.8
        self.jumpSpeed = -16

        #player status
        self.status = 'idle'
        self.facingRight = True
        self.onGround = False
        self.onCeiling = False
        self.onLeft = False
        self.onRight = False

    def importCharacterAssets(self):
        characterPath = 'graphics/character/'
        self.animations = {'idle': [], 'run': [], 'jump': [], 'fall': []}

        for animation in self.animations.keys():
            fullPath = characterPath + animation
            self.animations[animation] = importFolder(fullPath)

    def importDustRunParticles(self):
        self.dusRunParticles = importFolder('graphics/character/dust_particles/run')

    def animate(self):
        animation = self.animations[self.status]

        #loop over the frame index
        self.frameIndex += self.animationSpeed
        if self.frameIndex >= len(animation):
            self.frameIndex = 0
        image = animation[int(self.frameIndex)]
        if self.facingRight:
            self.image = image
        else:
            flippedImage = pygame.transform.flip(image, True, False)
            self.image = flippedImage

        # set the player rectangle
        # on ground
        if self.onGround and self.onRight:
            self.rect = self.image.get_rect(bottomright = self.rect.bottomright)
        elif self.onGround and self.onLeft:
            self.rect = self.image.get_rect(bottomleft=self.rect.bottomleft)
        elif self.onGround:
            self.rect = self.image.get_rect(midbottom=self.rect.midbottom)
        # on ceiling
        elif self.onCeiling and self.onRight:
            self.rect = self.image.get_rect(topright = self.rect.topright)
        elif self.onCeiling and self.onLeft:
            self.rect = self.image.get_rect(topleft=self.rect.topleft)
        elif self.onCeiling:
            self.rect = self.image.get_rect(midtop=self.rect.midtop)

    def runDustAnimation(self):
        if self.status == 'run' and self.onGround:
            # loop over frame index
            self.dustFrameIndex += self.dustAnimationSpeed
            if self.dustFrameIndex >= len(self.dusRunParticles):
                self.dustFrameIndex = 0

            dustParticle = self.dusRunParticles[int(self.dustFrameIndex)]

            if self.facingRight:
                pos = self.rect.bottomleft - pygame.math.Vector2(6, 10)
                self.displaySurface.blit(dustParticle, pos)
            else:
                pos = self.rect.bottomright - pygame.math.Vector2(6, 10)
                flippedDustParticle = pygame.transform.flip(dustParticle, True, False)
                self.displaySurface.blit(flippedDustParticle, pos)


    def getInput(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_d]:
            self.direction.x = 1
            self.facingRight = True
        elif keys[pygame.K_a]:
            self.direction.x = -1
            self.facingRight = False
        else:
            self.direction.x = 0

        if keys[pygame.K_SPACE] and self.onGround:
            self.jump()
            self.createJumpParticles(self.rect.midbottom)

    def getStatus(self):
        # get player status (for animation)
        if self.direction.y < 0:
            self.status = 'jump'
        elif self.direction.y > 0.8:
            self.status = 'fall'
        else:
            if self.direction.x != 0:
                self.status = 'run'
            else:
                self.status = 'idle'

    def applyGravity(self):
        self.direction.y += self.gravity
        self.rect.y += self.direction.y

    def jump(self):
        self.direction.y = self.jumpSpeed

    def update(self):
        self.getInput()
        self.getStatus()
        self.animate()
        self.runDustAnimation()