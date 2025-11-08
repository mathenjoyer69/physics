import pygame
import random
from pygame.math import Vector2

pygame.init()

class Button:
    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)

    def clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

class Circle:
    def __init__(self, radius, color, pos, velocity=(0, 0), mass=0):
        self.radius = radius
        self.color = color
        self.mass = mass
        self.pos = Vector2(pos)
        self.velocity = Vector2(velocity)
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.radius*2, self.radius*2)
        self.rect.center = (int(self.pos.x), int(self.pos.y))

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.pos[0], self.pos[1]), self.radius)

    def sync(self):
        self.rect.center = (int(self.pos.x), int(self.pos.y))

    def collide_circle(self, other):
        return self.rect.colliderect(other.rect)

class Simulation:
    def __init__(self, width, height, gravity=0.6, bounce=0.8):
        self.screen = pygame.display.set_mode((width, height))
        self.width = width
        self.height = height
        self.bounce = bounce
        self.clock = pygame.time.Clock()
        self.running = True
        self.gravity = gravity
        self.objects = []
        self.add = Button(720, 100, 50, 50, (255,255,255))
        self.ground = pygame.Rect(0, height-20, width, 40)

    def update(self):
        for object in self.objects:
            object.velocity.y += self.gravity
            object.pos += object.velocity
            object.sync()

            object.rect.topleft = object.pos
            if object.rect.colliderect(self.ground) and object.velocity[1] > 0:
                object.rect.bottom = self.ground.top
                object.pos.y = object.rect.centery
                object.velocity.y *= -self.bounce

                object.velocity.x *= 0.98
                if abs(object.velocity.x) < 0.05:
                    object.velocity.x = 0

            if object.rect.left < 0 and object.velocity.x < 0:
                object.rect.left = 0
                object.pos.x = object.rect.centerx
                object.velocity.x *= -self.bounce
            if object.rect.right > self.width and object.velocity.x > 0:
                object.rect.right = self.width
                object.pos.x = object.rect.centerx
                object.velocity.x *= -self.bounce

            for object2 in self.objects:
                if object2 is object:
                    continue
                if object.collide_circle(object2):
                    if object.rect.left < object2.rect.right and object.velocity.x < 0:
                        object.velocity.x *= -self.bounce
                    elif object.rect.right > object2.rect.left and object.velocity.x > 0:
                        object.velocity.x *= -self.bounce
                    elif object.rect.top < object2.rect.bottom and object.velocity.y < 0:
                        object.velocity.y *= -self.bounce
                    elif object.rect.bottom > object2.rect.top and object.velocity.y > 0:
                        object.velocity.y *= -self.bounce
    def draw(self):
        self.screen.fill((0,0,0))
        self.add.draw(self.screen)
        pygame.draw.rect(self.screen, (140,255,255), self.ground)
        for object in self.objects:
            object.draw(self.screen)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.add.clicked(event.pos):
                new_pos = (random.randint(100, self.width - 100), random.randint(100, 200))
                new_vel = (random.uniform(-4, 4), random.uniform(-2, 0))
                #new_vel = (0, 10)
                #new_pos = (100, 500)
                new_circle = Circle(10, (255, 255, 255), new_pos, new_vel)
                self.objects.append(new_circle)

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                self.handle_event(event)
            self.update()
            self.draw()
            self.clock.tick(60)
            pygame.display.flip()

def main():
    simulation = Simulation(800, 600)
    simulation.run()

main()