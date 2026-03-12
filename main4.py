import pygame
import math
import random

WIDTH, HEIGHT = 1600, 800
FPS = 60

M = 1.8

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
BLUE = (0,0,255)
GREEN = (0,255,0)

obstacles = [
    pygame.Rect(600,250,250,50),
    pygame.Rect(810,350,40,100),
    pygame.Rect(142,612,40,150),
    pygame.Rect(500,650,200,20),
    pygame.Rect(400,250,30,200),
    pygame.Rect(75,50,20,130),
    pygame.Rect(1500,650,20,130),
    pygame.Rect(1200,200,20,150),
    pygame.Rect(1300,50,80,20),
    pygame.Rect(700,50,20,80),
    pygame.Rect(1100,500,30,150),
]

circles = [
    pygame.Rect(150,300,20,20),
    pygame.Rect(500,500,20,20),
    pygame.Rect(800,200,20,20),
]

portes = [
    pygame.Rect(10,10,30,30),
    pygame.Rect(1550,750,30,30),
]

fromage = [
    pygame.Rect(250,250,20,20),
    pygame.Rect(1300,650,20,20),
    pygame.Rect(750,350,20,20),
]

def pb(x):
    if x < 0.5: return 0.
    elif x > 1.: return 1.
    else: return 2.*x - 1.

def ps(x):
    if x < 0. or x > 1.: return 0.
    elif x < 0.5: return 2.*x
    else: return 2. - 2.*x

def nb(x): return pb(-x)
def ns(x): return ps(-x)

def ze(x):
    if abs(x) > 0.5: return 0.
    else: return 1. - 2.*abs(x)

rsr = [(pb,0.1),(ps,0.5),(ze,1.),(ns,-0.5),(nb,-0.1)]

def sugeno(a, br):
    c=0.; sc=0.
    for mu,cc in br:
        c += mu(a)*cc
        sc += mu(a)
    return 0. if sc==0 else c/sc

class Entity:

    def __init__(self,x,y,direction,color,speed,turn):
        self.x=x
        self.y=y
        self.direction=direction
        self.color=color
        self.speed=speed
        self.turn=turn

    def move(self):
        self.x += self.speed*math.cos(self.direction)
        self.y += self.speed*math.sin(self.direction)

    def draw(self,screen,r):

        pygame.draw.circle(screen,self.color,(int(self.x),int(self.y)),r)

        dx=int(self.x+20*math.cos(self.direction))
        dy=int(self.y+20*math.sin(self.direction))

        pygame.draw.line(screen,self.color,(int(self.x),int(self.y)),(dx,dy),2)

def keep_in_bounds(e):

    if e.x<=0 or e.x>=WIDTH:
        e.direction=math.pi-e.direction

    if e.y<=0 or e.y>=HEIGHT:
        e.direction=-e.direction

    e.x=max(0,min(WIDTH,e.x))
    e.y=max(0,min(HEIGHT,e.y))

def block_obstacles(e,px,py):

    r=pygame.Rect(e.x-10,e.y-10,20,20)

    for o in obstacles:
        if r.colliderect(o):
            e.x=px
            e.y=py
            return

def dist(x1,y1,x2,y2):
    return math.hypot(x1-x2,y1-y2)

def fromage_plus_proche(x,y):

    best=None
    dmin=float("inf")

    for f in fromage:
        d=dist(x,y,f.centerx,f.centery)

        if d<dmin:
            dmin=d
            best=f

    return best

def obstacle_proche(x,y):

    best=None
    dmin=float("inf")

    for o in obstacles:

        d=dist(x,y,o.centerx,o.centery)

        if d<dmin:
            dmin=d
            best=o

    return best

def dans_obstacle(x,y):

    for o in obstacles:
        if o.collidepoint(x,y):
            return True

    return False

def dans_cercle(x,y):

    for c in circles:
        if c.collidepoint(x,y):
            return True

    return False

def souris_plus_proche(chat,souris_list):

    best=None
    dmin=float("inf")

    for s in souris_list:

        d=dist(chat.x,chat.y,s.x,s.y)

        if d<dmin:
            dmin=d
            best=s

    return best

def main():

    pygame.init()

    screen=pygame.display.set_mode((WIDTH,HEIGHT))
    clock=pygame.time.Clock()

    placing=True
    positions=[]

    while placing:

        screen.fill(WHITE)

        for o in obstacles:
            pygame.draw.rect(screen,BLACK,o)

        for c in circles:
            pygame.draw.circle(screen,GREEN,c.center,15)

        for p in portes:
            pygame.draw.rect(screen,(150,67,34),p)

        for f in fromage:
            pygame.draw.rect(screen,(255,215,0),f)

        for event in pygame.event.get():

            if event.type==pygame.QUIT:
                pygame.quit()
                return

            if event.type==pygame.MOUSEBUTTONDOWN:

                positions.append(pygame.mouse.get_pos())

                if len(positions)==2:
                    placing=False

        for i,pos in enumerate(positions):

            color=BLUE if i==0 else RED
            pygame.draw.circle(screen,color,pos,6)

        pygame.display.flip()
        clock.tick(FPS)

    (xc,yc),(xs,ys)=positions

    chat=Entity(xc,yc,math.atan2(ys-yc,xs-xc),BLUE,4*M,0.25)

    souris_list=[Entity(xs,ys,math.atan2(yc-ys,xc-xs),RED,4,2.0)]

    running=True
    step=0

    while running and step<2500:

        for event in pygame.event.get():

            if event.type==pygame.QUIT:
                running=False

            if event.type==pygame.MOUSEBUTTONDOWN:

                mx,my=pygame.mouse.get_pos()

                direction=random.uniform(0,2*math.pi)

                souris_list.append(Entity(mx,my,direction,RED,4,2.0))

        screen.fill(WHITE)

        for o in obstacles:
            pygame.draw.rect(screen,BLACK,o)

        for c in circles:
            pygame.draw.circle(screen,GREEN,c.center,15)

        for f in fromage:
            pygame.draw.rect(screen,(255,215,0),f)

        for p in portes:
            pygame.draw.rect(screen,(150,67,34),p)

        if len(souris_list)==0:
            print("plus de souris")
            break

        cible=souris_plus_proche(chat,souris_list)

        dx=cible.x-chat.x
        dy=cible.y-chat.y

        target=math.atan2(dy,dx)

        diff=(target-chat.direction+math.pi)%(2*math.pi)-math.pi

        if abs(diff)>chat.turn:
            chat.direction+=chat.turn if diff>0 else -chat.turn
        else:
            chat.direction=target

        px,py=chat.x,chat.y

        chat.move()

        keep_in_bounds(chat)

        block_obstacles(chat,px,py)

        if chat.x==px and chat.y==py:
            chat.direction+=math.pi/2

        chat.draw(screen,10)

        for souris in souris_list[:]:

            d_chat=dist(chat.x,chat.y,souris.x,souris.y)

            if d_chat<250:
                souris.speed=6
            else:
                souris.speed=4

            a=(chat.direction-souris.direction)/math.pi
            souris.direction+=souris.turn*sugeno(a,rsr)

            souris.direction+=random.uniform(-0.2,0.2)

            souris.move()

            keep_in_bounds(souris)

            souris.draw(screen,7)

            if abs(chat.x-souris.x)+abs(chat.y-souris.y)<12:

                print("le chat a attrapé une souris")

                souris_list.remove(souris)

        pygame.display.flip()

        clock.tick(FPS)

        step+=1

    pygame.quit()

if __name__=="__main__":
    main()