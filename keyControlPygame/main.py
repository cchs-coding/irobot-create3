# Example file showing a basic pygame "game loop"
import pygame
from irobot_edu_sdk.backend.bluetooth import Bluetooth
from irobot_edu_sdk.robots import event, hand_over, Color, Robot, Create3
from irobot_edu_sdk.music import Note


robot = Create3(Bluetooth("iRobot-880B6E68691240E6A18DAA"))


@event(robot.when_play)
async def play(robot):


    print("Yes")
    # Global Variable for left wheel and right wheel, and speed
    leftWheel = 0
    rightWheel = 0

    speed = 50
    
    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True

    print("Controls Inititated")

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill the screen with a color to wipe away anything from last frame
        screen.fill("white")

        # RENDER YOUR GAME HERE


        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(10)

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            leftWheel += speed
            rightWheel += speed
        if keys[pygame.K_s]:
            leftWheel += speed * -1
            rightWheel += speed * -1
        if keys[pygame.K_a]:
            leftWheel /= 2
        if keys[pygame.K_d]:
            rightWheel /= 2

        await robot.set_wheel_speeds(leftWheel, rightWheel)
        leftWheel = 0
        rightWheel = 0
            
    # Old method of using a ton of IF statements to check for each type of key press

    #        if keys[pygame.K_w] and keys[pygame.K_a]:
    #            await robot.set_wheel_speeds(speed / 2, speed)
    #        elif keys[pygame.K_w] and keys[pygame.K_d]:
    #            await robot.set_wheel_speeds(speed, speed / 2)
    #        elif keys[pygame.K_s] and keys[pygame.K_a]:
    #            await robot.set_wheel_speeds(speed / -2, speed * -1)
    #        elif keys[pygame.K_s] and keys[pygame.K_d]:
    #            await robot.set_wheel_speeds(speed * -1, speed / -2)
    #        elif keys[pygame.K_w]:
    #           await robot.set_wheel_speeds(speed, speed)
    #        elif keys[pygame.K_a]:
    #            await robot.set_wheel_speeds(speed * -1, speed)
    #        elif keys[pygame.K_d]:
    #            await robot.set_wheel_speeds(speed, speed * -1)
    #        elif keys[pygame.K_s]:
    #            await robot.set_wheel_speeds(speed * -1, speed * -1)
    #        else:
    #            await robot.set_wheel_speeds(0, 0)

            
robot.play()
pygame.quit()