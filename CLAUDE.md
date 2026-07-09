# Platformer

2D side-scrolling platformer built with pygame. No framework beyond pygame, no build step.

## Run

```bash
pip install pygame
python main.py
```

## Structure

```
main.py       # entry point: pygame init, 1200x700 window, 60 FPS loop, calls level.run()
level.py      # level/world setup, tile+player collision, horizontal camera scroll
player.py     # player sprite: idle/run/jump/fall animations, gravity, input (A/D move, SPACE jump)
particles.py  # jump/land dust particle effects
tiles.py      # platform tile sprite (64x64)
support.py    # importFolder() — loads PNG sequences for animations
settings.py   # levelMap (ASCII rows: 'X' = block, 'P' = player spawn), tileSize=64
graphics/     # character + dust PNG sequences (loaded by path — don't move/rename)
```

## Conventions & gotchas

- Level layout is the ASCII `levelMap` in settings.py — edit the map, not level.py, to change level geometry.
- Collision is rect-based and split into horizontal then vertical passes in level.py — keep that order or wall/floor clipping breaks.
- Animations load from graphics/ subfolder names; renaming folders breaks importFolder().
- PascalCase classes, snake_case functions/variables, per-frame logic in `update()` methods.
- Keep it simple — this is a learning project, no over-engineering.
