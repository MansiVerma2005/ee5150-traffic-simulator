import matplotlib.pyplot as plt
import numpy as np

COLORS = ['red', 'blue', 'green', 'orange', 'purple', 'cyan', 'magenta']

def draw_frame(sim):
    fig, ax = plt.subplots(figsize=(7, 5))

    # ---- DRAW ROADS ----
    for road in sim.roads:
        x1, y1 = road.start.x, road.start.y
        x2, y2 = road.end.x, road.end.y

        ax.plot([x1, x2], [y1, y2], color='black', linewidth=2)

        # arrow
        dx, dy = x2 - x1, y2 - y1
        ax.arrow(x1 + 0.5*dx, y1 + 0.5*dy,
                 0.001*dx, 0.001*dy,
                 head_width=0.05, color='black')

    # ---- DRAW VEHICLES ----
    for road in sim.roads:
        n = len(road.queue)

        for i, item in enumerate(road.queue):
            v = item[0]  # because now queue stores [vehicle, time]

            ratio = (i + 1) / (n + 1)

            x = road.start.x + (road.end.x - road.start.x) * ratio
            y = road.start.y + (road.end.y - road.start.y) * ratio

            color = COLORS[hash(v.destination.id) % len(COLORS)]
            ax.scatter(x, y, color=color, s=40)

    # ---- DRAW JUNCTIONS ----
    for j in sim.junctions:
        ax.scatter(j.x, j.y, color='black', s=80)
        ax.text(j.x + 0.02, j.y + 0.02, j.id)

    ax.set_title(f"Time: {sim.time}")
    ax.set_aspect('equal')
    ax.grid(alpha=0.2)

    # convert plot to image array
    fig.canvas.draw()
    image = np.frombuffer(fig.canvas.tostring_rgb(), dtype='uint8')
    image = image.reshape(fig.canvas.get_width_height()[::-1] + (3,))

    # after plotting everything
    
    handles = []
    labels = []
    
    for dest in set(v.destination for road in sim.roads for v, _ in road.queue):
        color = COLORS[hash(dest.id) % len(COLORS)]
        handles.append(plt.Line2D([0], [0], marker='o', color='w',
                                  markerfacecolor=color, markersize=8))
        labels.append(f"To {dest.id}")
    
    if handles:
        ax.legend(handles, labels, loc='upper right')

    plt.close(fig)
    return image
