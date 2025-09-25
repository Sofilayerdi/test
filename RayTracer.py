import pygame
import random
from gl import *
from BMP_Writer import GenerateBMP
from model import Model
from OBJLoader import OBJ
from figures import *
from lights import *
from material import REFLECTIVE, OPAQUE, TRANSPARENT, Material
from BMPTexture import BMPTexture

width = 250
height = 250

screen = pygame.display.set_mode((width, height), pygame.SCALED)
clock = pygame.time.Clock()

rend = Renderer(screen)
rend.envMap = BMPTexture("sky.bmp")

brick = Material(diffuse = [1, 0, 0])
grass = Material(diffuse = [0, 1, 0], spec = 32, ks = 0.4)
mirror = Material(diffuse= [0.9, 0.9, 0.9], spec = 128, ks = 0.5, matType = REFLECTIVE)
blueMirror = Material(diffuse = [0, 0, 0.9], spec = 64, ks = 0.2, matType = REFLECTIVE)

glass = Material(diffuse = [1, 1, 1], ior = 1.5, matType= TRANSPARENT)



#rend.scene.append(Sphere(position=[-2, 0, -5], radius=1.0, material=brick))
#rend.scene.append(Sphere(position=[3, 1, -5], radius=1.5, material=grass))
#rend.scene.append(Sphere(position=[1, 0, -5], radius=0.5, material=grass))

rend.scene.append(Plane(position=[0, -1.5, 0], normal = [0, 1, 0], material = grass))
rend.scene.append(Disk(position=[0, -1, -5], normal = [0, 1, 0], radius= 0.5, material = mirror))
rend.scene.append(AABB(position=[2, 1.5, -7], sizes = [1,1,1], material= glass))
rend.scene.append(Triangle(A = [-1, 0, -3], B = [0, 1, -3], C = [1, 0, -3], material= brick))


rend.lights.append(AmbientLight())
rend.lights.append(DirectionalLight(direction = [-1, -1, -1]))
#rend.lights.append(PointLight(position = [0, 0, -4]))
rend.lights.append(SpotLight(intensity= 2, position = [0, 2, -5]))

                   

# rend.glRender()

isRunning = True
while isRunning:
    deltaTime = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                rend.camera.translation[0] += 0.1
            elif event.key == pygame.K_LEFT:
                rend.camera.translation[0] -= 0.1

            elif event.key == pygame.K_UP:
                rend.camera.translation[1] += 0.1
            elif event.key == pygame.K_DOWN:
                rend.camera.translation[1] -= 0.1


            elif event.key == pygame.K_q:
                rend.camera.translation[2] += 2 * deltaTime  
            elif event.key == pygame.K_e:
                rend.camera.translation[2] -= 2 * deltaTime


            elif event.key == pygame.K_a:
                rend.camera.rotation[1] -= 45 * deltaTime
            elif event.key == pygame.K_d:
                rend.camera.rotation[1] += 45 * deltaTime
            elif event.key == pygame.K_w:
                rend.camera.rotation[0] -= 45 * deltaTime
            elif event.key == pygame.K_s:
                rend.camera.rotation[0] += 45 * deltaTime
        

    

    #rend.glClearBackground()
    rend.glRender()


GenerateBMP("output.bmp", width, height, 3, rend.frameBuffer)
pygame.quit()