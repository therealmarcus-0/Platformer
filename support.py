from os import walk
import pygame

def importFolder(path):
    surfaceList = []

    for _, __, imgFiles in walk(path):
        for image in imgFiles:
            fullPath = path + '/' + image
            imageSurface = pygame.image.load(fullPath).convert_alpha()
            surfaceList.append(imageSurface)

    return surfaceList
