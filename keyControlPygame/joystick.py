# Example file showing a basic pygame "game loop"
import pygame
from irobot_edu_sdk.backend.bluetooth import Bluetooth
from irobot_edu_sdk.robots import event, hand_over, Color, Robot, Create3
from irobot_edu_sdk.music import Note

robot = Create3(Bluetooth("iRobot-880B6E68691240E6A18DAA"))
# pygame setup

@event(robot.when_play)
async def play(robot):

    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True

    pygame.joystick.init()

    print("Controls Inititated")

    # Initilizes controller connected to computer. Must be a range from 0 to joystick.get_count() - 1
    joystick = pygame.joystick.Joystick(0)

    # Variables for axis to set to labels
    axis0 = 0
    axis1 = 0
    axis2 = 0
    axis3 = 0

    while running:
    # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # fill the screen with a color to wipe away anything from last frame
        screen.fill("white")

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(10)

        # get_axis returns an integer
        # Axis zero is x axis of left stick: -1 is left and +1 is right

        axis0 = joystick.get_axis(0)
        axis1 = joystick.get_axis(1)
        axis2 = joystick.get_axis(2)
        axis3 = joystick.get_axis(3)
        
        leftWheel += axis0 * 50 
        rightWheel += axis1 * 50
        leftW1heel += axis2 * 50 # speed * -1
        rightWheel += axis3 * 50 # speed * -1
        leftWheel /= 2
        rightWheel /= 2

        await robot.set_wheel_speeds(leftWheel, rightWheel)

        leftWheel = 0
        rightWheel = 0
                
robot.play()
pygame.quit()