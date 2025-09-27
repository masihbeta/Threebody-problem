import pygame
import math
import sys

WIDTH = 800
HEIGHT = 600

G = 6.6743e-11        
EPS = 1e-1   #برای دوری کن از تکینگی و تقسیم شدن بر صفر         


SCALE = 0.8           
DT = 0.5              

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 15)


class Body:
    def __init__(self, vx, vy, x, y, mass, color, radius):
        self.vx = vx
        self.vy = vy
        self.x = x
        self.y = y
        self.mass = mass
        self.color = color
        self.radius = radius

        self.fx = 0.0
        self.fy = 0.0
        self.ax = 0.0
        self.ay = 0.0

    def draw(self, surf):
        screen_x = int(self.x * SCALE + WIDTH // 2)
        screen_y = int(self.y * SCALE + HEIGHT // 2)
        pygame.draw.circle(surf, self.color, (screen_x, screen_y), self.radius)


sun1 = Body(0.02, 0.1, 0.0, 100.0, 1.9e11, (255, 255, 255), 5)
sun2 = Body(0.0, 0.0, 100.0, 0.0, 1.9e11, (255, 255, 0), 13)
sun3 = Body(0.0, 0.1, -100.0, 0.0, 1.9e11, (255, 0, 0), 8)

bodies = [sun1, sun2, sun3]

def initial_forces(bodies):
    for b in bodies:
        b.fx = b.fy = 0.0

def compute_forces(bodies):

    initial_forces(bodies)
    n = len(bodies)
    for i in range(n):
        bi = bodies[i]
        for j in range(i + 1, n):
            bj = bodies[j]
            dx = bj.x - bi.x
            dy = bj.y - bi.y
            r2 = dx * dx + dy * dy + EPS * EPS  
            r = math.sqrt(r2)
            if r == 0:
                continue
           
            f = G * bi.mass * bj.mass / r2
           
            fx = f * dx / r
            fy = f * dy / r
           
            bi.fx += fx
            bi.fy += fy
            bj.fx -= fx
            bj.fy -= fy


def update_acceleration(bodies):
    for b in bodies:
        b.ax = b.fx / b.mass
        b.ay = b.fy / b.mass


compute_forces(bodies)
update_acceleration(bodies)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    for b in bodies:
        b.draw(screen)

    for b in bodies:
        b.vx += 0.5 * b.ax * DT
        b.vy += 0.5 * b.ay * DT

    for b in bodies:
        b.x += b.vx * DT
        b.y += b.vy * DT

 
    compute_forces(bodies)
    update_acceleration(bodies)

    for b in bodies:
        b.vx += 0.5 * b.ax * DT
        b.vy += 0.5 * b.ay * DT

    def force_display(b1, b2):
        dx = b2.x - b1.x
        dy = b2.y - b1.y
        r2 = dx * dx + dy * dy + EPS * EPS
        if r2 == 0:
            return 0.0
        return G * b1.mass * b2.mass / r2

    f12 = force_display(sun1, sun2)
    f13 = force_display(sun1, sun3)
    f23 = force_display(sun2, sun3)

    sun1Force = font.render(f"Force white->yellow:  {f12:.3e}", True, (255, 255, 255))
    sun2Force = font.render(f"Force white->red:     {f13:.3e}", True, (255, 255, 255))
    sun3Force = font.render(f"Force yellow->red:    {f23:.3e}", True, (255, 255, 255))

    screen.blit(sun1Force, (10, 10))
    screen.blit(sun2Force, (10, 30))
    screen.blit(sun3Force, (10, 50))

    pygame.display.flip()
    screen.fill((0, 0, 0))
    clock.tick(120)
