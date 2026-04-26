class Sink:
    def __init__(self, junction):
        self.junction = junction
        self.received = []

    def collect(self, vehicle):
        self.received.append(vehicle)