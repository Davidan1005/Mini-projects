import pygame
import sys
import random


current = 0


def draw_fractal(points):

    pygame.init()
    screen = pygame.display.set_mode((1200, 750))
    pygame.display.set_caption("Fractal")
    plotted = 0

    screen_rect = screen.get_rect()
    point1_rect = pygame.Rect(600, 20, 10, 10)
    point2_rect = pygame.Rect(20, 730, 10, 10)
    point3_rect = pygame.Rect(1180, 730, 10, 10)
    end_rect = pygame.Rect(0, 0, 100, 100)
    # First argument is x position starting from the left
    # Second argument is y position starting from the right
    home_point_color = 255, 60, 60
    plot_color = 60, 255, 60
    end_color = 255, 255, 255

    # start = 0
    # current = point2_rect

    def plot_points():
        global current

        """Plot points using the rules for the fractal"""
        if current == 0:
            current = point1_rect
            next = random.choice([point2_rect, point3_rect])
            current = pygame.Rect(
                (current.centerx+next.centerx)/2, (current.centery+next.centery)/2, 1, 1)
            pygame.draw.rect(screen, plot_color, current)

        else:
            next = random.choice([point1_rect, point2_rect, point3_rect])
            current = pygame.Rect(
                (current.centerx+next.centerx)/2, (current.centery+next.centery)/2, 1, 1)
            pygame.draw.rect(screen, plot_color, current)

        # end_point = random.choice([point1_rect, point2_rect, point3_rect])

        # if start_point == 0:
        #     start_point = point1_rect
        #     start = start_point
        #     end_point = random.choice([point1_rect, point2_rect, point3_rect])
        #     current_point = pygame.Rect(
        #         (start_point.centerx+end_point.centerx)/2, (start_point.centery+end_point.centery)/2, 10, 10)
        #     current = current_point
        #     pygame.draw.rect(screen, plot_color, current_point)

        # else:
        #     current_point = pygame.Rect(
        #         (current_point.centerx+end_point.centerx)/2, (current_point.centery+end_point.centery)/2, 10, 10)
        #     current = current_point
        #     pygame.draw.rect(screen, plot_color, current_point)

        # return current

    while True:
        plotted += 1

        pygame.draw.rect(screen, home_point_color, point1_rect)
        pygame.draw.rect(screen, home_point_color, point2_rect)
        pygame.draw.rect(screen, home_point_color, point3_rect)

        if plotted < points:

            plot_points()

            print("point " + str(plotted) + " plotted")
        if plotted == points:
            pygame.draw.rect(screen, end_color, end_rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        pygame.display.flip()


draw_fractal(100000)
