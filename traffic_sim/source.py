import random
from traffic_sim.vehicle import Vehicle
from traffic_sim.routing import bfs_path

class Source:
    def __init__(self, junction, rate, destinations, graph):
        self.junction = junction
        self.rate = rate
        self.destinations = destinations
        self.graph = graph
        self.counter = 0

    def generate(self, sim):
        vehicles = []

        if random.random() < self.rate:
            dest = random.choice(self.destinations)

            path = bfs_path(self.graph, self.junction, dest)

            if path and len(path) > 1:
                v = Vehicle(self.counter, self.junction, dest, path)
                self.counter += 1

                # put vehicle on FIRST ROAD
                next_junction = path[1]

                for road in self.junction.out_roads:
                    if road.end == next_junction:
                        if road.can_enter():
                            road.enter(v)
                            vehicles.append(v)
                        break

        return vehicles