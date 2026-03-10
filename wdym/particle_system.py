import arcade
import random


def create_particles(x, y):

    particles = arcade.SpriteList()

    for i in range(20):
        particle = arcade.SpriteCircle(4, arcade.color.WHITE)
        particle.center_x = x
        particle.center_y = y

        particle.change_x = random.uniform(-3, 3)
        particle.change_y = random.uniform(-3, 3)

        particles.append(particle)

    return particles