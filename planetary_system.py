import matplotlib.patches as patches
import time
from planetary_system_body import Star, Planet, Comet, PlanetarySystemBody
from draw_utility import DrawUtility


class PlanetarySystem:
    SCALE = 4e11  # width and height of plotting window in meters

    def __init__(self):
        self.bodies = []

    def add_body(self, body):
        self.bodies.append(body)

    def remove_body(self, body):
        self.bodies.remove(body)

    def update_all_pos(self):
        comet = None
        for i in range(0, len(self.bodies)):
            fx = 0
            fy = 0
            for j in range(0, len(self.bodies)):
                if i != j:
                    fx, fy = self.bodies[i].calculate_forces(self.bodies[j], fx, fy)
            self.bodies[i].move(fx, fy)
            if isinstance(self.bodies[i], Comet) and self.bodies[i].is_off_screen():
                comet = self.bodies[i]

        if comet is not None:
            self.bodies.remove(comet)
            travel_time = int(round(time.time())) - comet.create_time
            # travel_time *= PlanetarySystemBody.DT * 100
            # travel_time /= 86400
            print(f'{comet.name} przeleciała dostępną przestrzeń w ciągu {travel_time} sekund')
            print(f'{comet.name} pokonała dystans = {comet.distance / PlanetarySystemBody.AU} AU')

    @staticmethod
    def create_patch(body):
        return patches.Circle(xy=(body.position[0] / PlanetarySystem.SCALE, body.position[1] / PlanetarySystem.SCALE),
                              radius=(body.radius / PlanetarySystem.SCALE))

    def add_bodies_to_system(self):
        Star(self, name='Kepler-90', mass=372899.52, radius=1100.61,
             distance=0, color=(246, 217, 63, 255), position=(0.5, 0.5))  # kepler-90

        mass = DrawUtility.draw(2, 2.6)  # mass = 2.27
        distance = DrawUtility.draw(0.070, 0.08)
        position_x = 0.5 - ((distance * PlanetarySystemBody.AU) / 200000000000 * 0.5)

        Planet(self, name='Kepler-90b', mass=mass, radius=100, position=(position_x, 0.5),
               distance=0.074, color=(231, 65, 69, 255), velocity=(0, 110874.38))  # kepler-90b

        mass = DrawUtility.draw(2, 3)  # mass = 2.3
        distance = DrawUtility.draw(0.15, 0.23)
        position_x = 0.5 - ((distance * PlanetarySystemBody.AU) / 200000000000 * 0.5)

        Planet(self, name='Kepler-90i', mass=mass, radius=105, position=(position_x, 0.5),
               distance=0.2, velocity=(0, 70483.63), color=(255, 108, 95, 255))  # kepler-90i

        mass = DrawUtility.draw(8, 9)  # mass = 8.6
        distance = DrawUtility.draw(0.30, 0.37)
        position_x = 0.5 - ((distance * PlanetarySystemBody.AU) / 200000000000 * 0.5)

        Planet(self, name='Kepler-90d', mass=mass, radius=230, position=(position_x, 0.5),
               distance=0.32, velocity=(0, 55722.21), color=(204, 126, 138, 255))  # kepler-90d

        mass = DrawUtility.draw(7, 8)  # mass = 7.56
        distance = DrawUtility.draw(0.40, 0.44)
        position_x = 0.5 - ((distance * PlanetarySystemBody.AU) / 200000000000 * 0.5)

        Planet(self, name='Kepler-90e', mass=mass, radius=200, position=(position_x, 0.5),
               distance=0.42, velocity=(0, 48638.33), color=(157, 114, 115, 255))  # kepler-90e

        mass = DrawUtility.draw(8, 9)  # mass = 8.65
        distance = DrawUtility.draw(0.47, 0.55)
        position_x = 0.5 - ((distance * PlanetarySystemBody.AU) / 200000000000 * 0.5)

        Planet(self, name='Kepler-90f', mass=mass, radius=250, position=(position_x, 0.5),
               distance=0.48, velocity=(0, 45496.99), color=(214, 98, 97, 255))  # kepler-90f

        mass = DrawUtility.draw(250, 260)  # mass = 254.2627
        distance = DrawUtility.draw(0.70, 0.75)
        position_x = 0.5 - ((distance * PlanetarySystemBody.AU) / 200000000000 * 0.5)

        Planet(self, name='Kepler-90g', mass=mass, radius=700, position=(position_x, 0.5),
               distance=0.71, velocity=(0, 37408.83), color=(240, 144, 44, 255))  # kepler-90g

        mass = DrawUtility.draw(370, 390)  # mass = 381.3941
        distance = DrawUtility.draw(0.95, 1.04)
        position_x = 0.5 - ((distance * PlanetarySystemBody.AU) / 200000000000 * 0.5)

        Planet(self, name='Kepler-90h', mass=mass, radius=800, position=(position_x, 0.5),
               distance=1, velocity=(0, 31521.24), color=(247, 148, 43, 255))  # kepler-90h
