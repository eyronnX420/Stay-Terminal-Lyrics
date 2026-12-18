
import os
import time
import math
import pygame

# ==========================================
# CUESHE - STAY | HEARTBREAK TERMINAL
# ==========================================

lyrics = [
    (0.0, "I"),
    (0.5, "think"),
    (1.0, "about"),
    (1.5, "it"),
    (2.0, "'Cause"),
    (2.5, "we"),
    (3.0, "only"),
    (3.5, "have"),
    (4.0, "one"),
    (4.5, "shot"),
    (5.0, "at"),
    (5.5, "destiny"),
    (6.0, "All"),
    (6.5, "I'm"),
    (7.0, "asking,"),
    (7.5, "could"),
    (8.0, "it"),
    (8.5, "possibly"),
    (9.0, "be"),
    (9.5, "you"),
    (10.0, "and"),
    (10.5, "me?"),
    (11.0, "So"),
    (11.5, "if"),
    (12.0, "you'd"),
    (12.5, "still"),
    (13.0, "go,"),
    (13.5, "I'll"),
    (14.0, "understand"),
    (15.0, "Would"),
    (15.5, "you"),
    (16.0, "give"),
    (16.5, "me"),
    (17.0, "something"),
    (18.0, "just"),
    (18.5, "to"),
    (19.0, "hold"),
    (19.5, "on"),
    (20.0, "to?"),
]

# ==========================================
# TERMINAL COLORS
# ==========================================

RED = "\033[1;31m"
WHITE = "\033[97m"
GRAY = "\033[90m"
RESET = "\033[0m"

# ==========================================
# 3D ROTATING BROKEN HEART
# ==========================================

def make_heart(angle):
    width = 39
    height = 15

    canvas = [[" " for _ in range(width)] for _ in range(height)]

    for i in range(360):
        t = math.radians(i)

        x = 16 * math.sin(t) ** 3
        y = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )

        # Rotate around vertical axis
        rotated_x = x * math.cos(angle)
        rotated_y = y
        depth = x * math.sin(angle)

        # Perspective
        scale = 1 + depth * 0.025

        px = int(width / 2 + rotated_x * 0.85 * scale)
        py = int(height / 2 - rotated_y * 0.48 * scale)

        if 0 <= px < width and 0 <= py < height:
            canvas[py][px] = "*"

    # Create broken-heart crack
    crack_x = width // 2
    for row in range(5, 11):
        col = crack_x + (row % 2)
        if 0 <= row < height and 0 <= col < width:
            canvas[row][col] = "X"

    return ["".join(row) for row in canvas]


# ==========================================
# DISPLAY SCREEN
# ==========================================

def show_screen(word, angle):
    os.system("cls")

    heart = make_heart(angle)

    print("\n")
    print(RED + "             C U E S H E" + RESET)
    print(WHITE + "                S T A Y" + RESET)
    print()

    for line in heart:
        print(RED + line.center(75) + RESET)

    print("\n")
    print(WHITE + word.center(75) + RESET)
    print()
    print(GRAY + "          " + "━" * 35 + RESET)


# ==========================================
# AUDIO INITIALIZATION
# ==========================================

pygame.mixer.init()
pygame.mixer.music.load("cueshe.mp3")

# ==========================================
# START MUSIC AND ANIMATION
# ==========================================

pygame.mixer.music.play()
start_time = time.time()

current_word = ""
lyric_index = 0
angle = 0

try:
    while pygame.mixer.music.get_busy():

        elapsed = time.time() - start_time

        # Update lyric when its timestamp arrives
        while (
            lyric_index < len(lyrics)
            and elapsed >= lyrics[lyric_index][0]
        ):
            current_word = lyrics[lyric_index][1]
            lyric_index += 1

        # Rotate heart continuously
        angle += 0.12

        if current_word:
            show_screen(current_word, angle)

        time.sleep(0.08)

except KeyboardInterrupt:
    pass

finally:
    pygame.mixer.music.stop()
    pygame.mixer.quit()

    os.system("cls")
    print(RED + "\n             C U E S H E" + RESET)
    print(WHITE + "                S T A Y" + RESET)
    print("\n")
