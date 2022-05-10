from planetary_system import PlanetarySystem
import matplotlib
import matplotlib.animation as animation
import matplotlib.collections as collections
import matplotlib.pyplot as plt
import time
from planetary_system_body import PlanetarySystemBody, Comet
from draw_utility import DrawUtility

N = 1200  # number of iterations
FPS = 300  # frames per second
SCALE = 4e11  # width and height of plotting window in meters
planetary_system = PlanetarySystem()
planetary_system.add_bodies_to_system()
circles = collections.PatchCollection([
    PlanetarySystem.create_patch(body)
    for body in planetary_system.bodies
])
seconds = 0
anim = None
random_event_time = int(round(DrawUtility.draw_time()))
random_event_last_time = 0


def test():
    global seconds, anim, random_event_last_time
    matplotlib.rc('animation', html='jshtml')
    fig, ax = plt.subplots(figsize=(8, 8))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    fig.canvas.manager.set_window_title('Układ Kepler-90')
    fig.canvas.mpl_connect('close_event', on_close)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.set_facecolor('xkcd:black')
    circles.set_color([body.color for body in planetary_system.bodies])
    ax.add_collection(circles)
    anim = animation.FuncAnimation(fig, update, interval=1000 / FPS, frames=N, blit=True)
    seconds = int(round(time.time()))
    random_event_last_time = seconds
    plt.show()


def update(f):
    global random_event_last_time
    current_seconds = int(round(time.time()))
    if current_seconds == (random_event_last_time + random_event_time):
        Comet(planetary_system)
        random_event_last_time = current_seconds
    planetary_system.update_all_pos()
    circles.set_paths([
        PlanetarySystem.create_patch(body)
        for body in planetary_system.bodies
    ])
    circles.set_color([body.color for body in planetary_system.bodies])
    return circles,


def on_close(event):
    anim.event_source.stop()
    current_seconds = int(round(time.time()))
    difference = current_seconds - seconds
    # # difference *= PlanetarySystemBody.DT * FPS
    # # difference /= 86400
    for i in range(1, len(planetary_system.bodies)):
        if planetary_system.bodies[i].rotations_number > 0:
            average_time = (planetary_system.bodies[i].last_lap_time - seconds) / planetary_system.bodies[i].rotations_number
        else:
            average_time = 0
        if not isinstance(planetary_system.bodies[i], Comet):
            print(f'Planeta {planetary_system.bodies[i].name} wykonała {planetary_system.bodies[i].rotations_number} '
                  f'obrotów wokół gwiazdy w ciągu {difference} sekund, wykonuje średnio jeden obrót co '
                  f'{average_time} sekund')


if __name__ == '__main__':
    test()
