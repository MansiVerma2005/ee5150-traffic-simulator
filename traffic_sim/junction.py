import random

def __hash__(self):
    return hash(self.id)

def __eq__(self, other):
    return self.id == other.id

class Junction:
    def __init__(self, jid, x=0, y=0):
        self.id = jid
        self.x = x
        self.y = y

        self.in_roads = []
        self.out_roads = []

    def add_in_road(self, road):
        self.in_roads.append(road)

    def add_out_road(self, road):
        self.out_roads.append(road)

    
    def step(self):
        for road in self.in_roads:
            vehicle = road.step()
    
            if vehicle:
                # IF destination reached → REMOVE vehicle
                if vehicle.current_node == vehicle.destination:
                    road.pop()   # remove from road
                    continue
    
                next_road = vehicle.get_next_road()
    
                if next_road and next_road.can_enter():
                    road.pop()
                    next_road.enter(vehicle)
                else:
                    # vehicle is stuck → increase wait time
                    vehicle.wait_time += 1