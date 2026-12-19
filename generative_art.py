"""
Generative Art: Random Spiral Flowers
Run:  python generative_art.py
Controls: click the window for a new artwork, press S to save, Q to quit.
No installs needed (uses Python's built-in turtle library).
"""

import colorsys
import random
import turtle

WIDTH, HEIGHT = 900, 900


def random_palette(n=6):
    """Pick a base hue and build a pleasing set of nearby colors."""
    base = random.random()
    colors = []
    for i in range(n):
        h = (base + i * random.uniform(0.04, 0.12)) % 1.0
        s = random.uniform(0.5, 0.95)
        v = random.uniform(0.7, 1.0)
        r, g, b = colorsys.hsv_to_rgb(h, s, v)
        colors.append((r, g, b))
    return colors


def draw_flower(t, x, y, palette):
    """Draw one flower made of overlapping rotated loops."""
    petals = random.choice([5, 6, 8, 10, 12, 16])
    size = random.randint(40, 140)
    angle = random.choice([60, 72, 90, 120, 144])
    turn = 360 / petals

    t.penup()
    t.goto(x, y)
    t.setheading(random.randint(0, 359))
    t.pendown()
    t.pensize(random.choice([1, 1, 2, 3]))

    for i in range(petals):
        t.pencolor(palette[i % len(palette)])
        for _ in range(2):
            t.circle(size, angle)
            t.left(180 - angle)
            t.circle(size, angle)
            t.left(180 - angle)
        t.right(turn)


def draw_artwork(t, screen):
    t.clear()
    palette = random_palette()
    screen.bgcolor(random.choice([(0.05, 0.05, 0.1), (0.98, 0.96, 0.92), (0.1, 0.1, 0.15)]))
    for _ in range(random.randint(5, 9)):
        x = random.randint(-WIDTH // 3, WIDTH // 3)
        y = random.randint(-HEIGHT // 3, HEIGHT // 3)
        draw_flower(t, x, y, palette)
    t.hideturtle()


def main():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Generative Art - click for a new one")
    screen.colormode(1.0)
    screen.tracer(0, 0)  # draw instantly; we update manually

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

    def regenerate(*_):
        draw_artwork(t, screen)
        screen.update()

    def save():
        canvas = screen.getcanvas()
        canvas.postscript(file="artwork.ps", colormode="color")
        print("Saved artwork.ps (open with an image viewer or convert to PNG).")

    regenerate()
    screen.onclick(regenerate)
    screen.onkey(save, "s")
    screen.onkey(screen.bye, "q")
    screen.listen()
    screen.mainloop()


if __name__ == "__main__":
    main()
