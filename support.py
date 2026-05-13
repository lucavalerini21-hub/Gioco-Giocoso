import pygame
import os

def import_folder(path):
    surface_list = []
    for _, __, img_files in os.walk(path):
        for image in sorted(img_files):
            full_path = path + '/' + image
            image_surf = pygame.image.load(full_path).convert_alpha()
            surface_list.append(image_surf)
    return surface_list

def import_cut_graphics(path, w, h):
    surface = pygame.image.load(path).convert_alpha()
    tile_num_x = surface.get_width() // w
    tile_num_y = surface.get_height() // h

    cut_tiles = []
    for row in range(tile_num_y):
        for col in range(tile_num_x):
            x = col * w
            y = row * h
            new_surf = pygame.Surface((w, h), flags=pygame.SRCALPHA)
            new_surf.blit(surface, (0, 0), pygame.Rect(x, y, w, h))
            cut_tiles.append(new_surf)
    return cut_tiles
