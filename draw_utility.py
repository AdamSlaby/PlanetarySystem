import random
import time


class DrawUtility:
    @staticmethod
    def draw(min_value, max_value) -> float:
        random.seed(int(round(time.time())))
        return random.uniform(min_value, max_value)

    @staticmethod
    def draw_position() -> (float, float):
        random.seed(int(round(time.time())))
        x = random.random()
        y = random.random()
        return x, y

    @staticmethod
    def draw_time() -> float:
        random.seed(int(round(time.time())))
        return random.randint(10, 30)

    @staticmethod
    def draw_velocity(average, standard_deviation) -> float:
        random.seed(int(round(time.time())))
        return random.normalvariate(average, standard_deviation)
