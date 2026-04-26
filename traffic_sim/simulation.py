class Simulation:
    def __init__(self):
        self.time = 0
        self.roads = []
        self.junctions = []
        self.sources = []
        self.vehicles = []

    def add_road(self, road):
        self.roads.append(road)
        road.start.add_out_road(road)
        road.end.add_in_road(road)

    def add_junction(self, junction):
        self.junctions.append(junction)

    def add_source(self, source):
        self.sources.append(source)

    def step(self):
        # generate vehicles
        for source in self.sources:
            new_vehicles = source.generate(self)
            self.vehicles.extend(new_vehicles)

        # move vehicles at junctions
        for j in self.junctions:
            j.step()

        self.time += 1

    def stats(self):
        total_wait = sum(v.wait_time for v in self.vehicles)
        avg_wait = total_wait / len(self.vehicles) if self.vehicles else 0

        print("Total vehicles:", len(self.vehicles))
        print("Average wait time:", round(avg_wait, 2))