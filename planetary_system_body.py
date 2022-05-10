import math
import time
from draw_utility import DrawUtility


class PlanetarySystemBody:
    DT = 2e3  # time step in seconds
    EARTH_MASS = 5.9722e24  # earth weight in kg
    EARTH_RADIUS = 6400000  # earth radius in m
    AU = 149597870700  # au in m
    G = 6.6743015e-11  # gravity constant
    SCALE = 4e11  # width and height of plotting window in meters

    def __init__(self, planetary_system, name, mass, radius, distance, color, position=(0, 0), velocity=(0, 0)):
        super().__init__()
        self.mass = mass * self.EARTH_MASS
        self.radius = radius * self.EARTH_RADIUS
        self.position = (position[0] * self.SCALE, position[1] * self.SCALE)
        self.color = (color[0] / 255, color[1] / 255, color[2] / 255, color[3] / 255)
        self.distance_to_star = distance * self.AU
        self.name = name
        self.last_lap_time = 0
        self.rotations_number = -1
        self.velocity = velocity
        self.distance = 0
        planetary_system.add_body(self)

    def move(self, fx, fy):
        ax = fx / self.mass
        ay = fy / self.mass
        self.velocity = (self.velocity[0] + (ax * self.DT), self.velocity[1] + (ay * self.DT))
        sx = self.velocity[0] * self.DT - 0.5 * ax * self.DT ** 2
        sy = self.velocity[1] * self.DT - 0.5 * ay * self.DT ** 2
        previous_position = (self.position[0] / self.SCALE, self.position[1] / self.SCALE)
        self.distance = self.distance + math.sqrt(sx ** 2 + sy ** 2)
        self.position = (self.position[0] + sx, self.position[1] + sy)
        self.increase_rotations_number(previous_position)

    def calculate_forces(self, body_2, fx, fy):
        dx = body_2.position[0] - self.position[0]
        dy = body_2.position[1] - self.position[1]
        distance = math.sqrt(dx ** 2 + dy ** 2)
        f = (self.G * self.mass * body_2.mass) / distance ** 2
        angle = math.atan2(dy, dx)
        fx += f * math.cos(angle)
        fy += f * math.sin(angle)
        return fx, fy

    def is_off_screen(self) -> bool:
        x = self.position[0] / self.SCALE
        y = self.position[1] / self.SCALE
        if x < 0 or x > 1 or y < 0 or y > 1:
            return True
        else:
            return False

    def increase_rotations_number(self, previous_position):
        if (self.position[0] / self.SCALE) < 0.5 < (self.position[1] / self.SCALE):
            if previous_position[1] <= 0.5:
                self.rotations_number += 1
                self.last_lap_time = int(round(time.time()))


class Star(PlanetarySystemBody):
    def __init__(self, planetary_system, name, mass, radius, distance, color, position=(0, 0), velocity=(0, 0)):
        super().__init__(planetary_system, name, mass, radius, distance, color, position, velocity)


class Planet(PlanetarySystemBody):
    def __init__(self, planetary_system, name, mass, radius, distance, color, position=(0, 0), velocity=(0, 0)):
        super().__init__(planetary_system, name, mass, radius, distance, color, position, velocity)


class Comet(PlanetarySystemBody):
    i = 1

    def __init__(self, planetary_system):
        mass = DrawUtility.draw(0, 1)
        self.create_time = int(round(time.time()))
        radius = DrawUtility.draw(50, 100)
        x, y = DrawUtility.draw_position()
        position = (x, y)
        distance = math.sqrt(x ** 2 + y ** 2)
        velocity = self.get_velocity(position)
        name = 'Kometa ' + str(Comet.i)
        Comet.i += 1
        color = (255, 255, 255, 255)
        super().__init__(planetary_system, name, mass, radius, distance, color, position, velocity)

    @staticmethod
    def get_velocity(position) -> (int, int):
        dx = 0.5 - position[0]
        dy = 0.65 - position[1]
        velocity = DrawUtility.draw_velocity(70000, 20000)
        angle = math.atan2(dy, dx)
        return velocity * math.cos(angle), velocity * math.sin(angle)
