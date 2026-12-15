# Example file showing a basic pygame "game loop"
import pygame
from irobot_edu_sdk.backend.bluetooth import Bluetooth
from irobot_edu_sdk.robots import event, hand_over, Color, Robot, Create3
from irobot_edu_sdk.music import Note

robot = Create3(Bluetooth("iRobot-880B6E68691240E6A18DAA"))
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

pygame.joystick.init()
joysticks = [pygame.joystick.Joystick(x) for x in range(pygame.joystick.get_count())]

print("Controls Inititated")

# Initilizes controller connected to computer. Must be a range from 0 to joystick.get_count() - 1
joystick = pygame.joystick.Joystick(0)


# Puts a font
font = pygame.font.Font(None, 36)

# Variables for axis to set to labels
axis0 = 0
axis1 = 0
axis2 = 0
axis3 = 0

LeftX = font.render(str(axis0), True, (255, 255, 255), (0, 0, 128))
LeftY = font.render(str(axis1), True, (255, 255, 255), (0, 0, 128))
RightX = font.render(str(axis2), True, (255, 255, 255), (0, 0, 128))
RightY = font.render(str(axis3), True, (255, 255, 255), (0, 0, 128))

text_rect0 = LeftX.get_rect(center=(300, 200))
text_rect1 = LeftY.get_rect(center=(600, 200))
text_rect2 = RightX.get_rect(center=(300, 400))
text_rect3 = RightY.get_rect(center=(600, 400))

@event(robot.when_play)
async def play(robot):
# poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")

    # RENDER YOUR GAME HERE

    screen.blit(LeftX, text_rect0)
    screen.blit(LeftY, text_rect1)
    screen.blit(RightX, text_rect2)
    screen.blit(RightY, text_rect3)


    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(10)

    # get_axis returns an integer
    # Axis zero is x axis of left stick: -1 is left and +1 is right

    axis0 = joystick.get_axis(0)
    axis1 = joystick.get_axis(1)
    axis2 = joystick.get_axis(2)
    axis3 = joystick.get_axis(3)

    LeftX = font.render(str(axis0), True, (255, 255, 255), (0, 0, 128))
    LeftY = font.render(str(axis1), True, (255, 255, 255), (0, 0, 128))
    RightX = font.render(str(axis2), True, (255, 255, 255), (0, 0, 128))
    RightY = font.render(str(axis3), True, (255, 255, 255), (0, 0, 128))
    
    sticks = pygame.joystick.get_pressed()

    leftWheel += axis0
    rightWheel += axis1
    leftW1heel += axis2 # speed * -1
    rightWheel += axis3 # speed * -1
    leftWheel /= 2
    rightWheel /= 2

    # await robot.set_wheel_speeds(leftWheel, rightWheel)
        
    # print("Left x axis: " + str(joystick.get_axis(0)))

    # print("Left y axis: " + str(joystick.get_axis(1)))

    # print("Right x axis: " + str(joystick.get_axis(2)))

    # print("Right y axis: " + str(joystick.get_axis(3)))

            
robot.play()
pygame.quit()