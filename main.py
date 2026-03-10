import pygame
import math

WIDTH, HEIGHT = 1600, 800
FPS = 60

M = 2 

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)


def pb(x):
    if x < 0.5:
        return 0.
    elif x > 1.:
        return 1.
    else:
        return 2.*x - 1.

def ps(x):
    if x < 0. or x > 1.:
        return 0.
    elif x < 0.5:
        return 2.*x
    else:
        return 2. - 2.*x

def nb(x):
    return pb(-x)

def ns(x):
    return ps(-x)

def ze(x):
    if abs(x) > 0.5:
        return 0.
    else:
        return 1. - 2.*abs(x)

def anyf(x):
    return 1.

rch = [(pb, -2.), (ps, -1.), (ze, 0.), (ns, 1.), (nb, 2.)]
rsr = [(pb, 0.1), (ps, 0.5), (ze, 1.), (ns, -0.5), (nb, -0.1)]

def sugeno(a, br):
    c = 0.
    sc = 0.
    for mu, cc in br:
        c += mu(a) * cc
        sc += mu(a)
    return 0. if sc == 0. else c / sc

class Entity:
    def __init__(self, x, y, direction, color, speed, turn):
        self.x = x
        self.y = y
        self.direction = direction
        self.color = color
        self.speed = speed
        self.turn = turn

    def move(self):
        self.x += self.speed * math.cos(self.direction)
        self.y += self.speed * math.sin(self.direction)

    def draw(self, screen, radius):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), radius)
        dx = int(self.x + 20 * math.cos(self.direction))
        dy = int(self.y + 20 * math.sin(self.direction))
        pygame.draw.line(screen, self.color, (int(self.x), int(self.y)), (dx, dy), 2)


def angle(xc, yc, xs, ys):
    if xs == xc:
        return math.pi/2 if ys > yc else -math.pi/2
    a = math.atan((ys - yc) / (xs - xc))
    if xs < xc:
        return a + math.pi if ys > yc else a - math.pi
    else:
        return a

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("glouglouglou")
    clock = pygame.time.Clock()

    placing = True
    positions = []
    while placing:
        screen.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.MOUSEBUTTONDOWN:
                positions.append(pygame.mouse.get_pos())
                if len(positions) == 2:
                    placing = False
        for i, pos in enumerate(positions):
            color = BLUE if i == 0 else RED
            pygame.draw.circle(screen, color, pos, 6)
        pygame.display.flip()
        clock.tick(FPS)

    (xc, yc), (xs, ys) = positions
    xc, yc, xs, ys = float(xc), float(yc), float(xs), float(ys)
    dc = math.atan2(ys - yc, xs - xc)
    ds = math.atan2(yc - ys, xc - xs)

    chat = Entity(xc, yc, dc, BLUE, 4*M, 0.7/M)
    souris = Entity(xs, ys, ds, RED, 4, 0.7)

    running = True
    max_steps = 500
    step = 0
    while running and step < max_steps:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill(WHITE)
        dx = souris.x - chat.x
        dy = souris.y - chat.y
        target_angle = math.atan2(dy, dx)
        diff = (target_angle - chat.direction + math.pi) % (2 * math.pi) - math.pi
        if abs(diff) > chat.turn:
            chat.direction += chat.turn if diff > 0 else -chat.turn
        else:
            chat.direction = target_angle
        a = (chat.direction - souris.direction) / math.pi
        souris.direction += souris.turn * sugeno(a, rsr)
       
        chat.move()
        souris.move()
        
        chat.draw(screen, 10)
        souris.draw(screen, 7)
        
        if abs(chat.x - souris.x) + abs(chat.y - souris.y) < 12:
            running = False
        pygame.display.flip()
        clock.tick(FPS)
        step += 1
    pygame.quit()

if __name__ == "__main__":
    main()
