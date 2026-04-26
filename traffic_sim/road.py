from collections import deque

class Road:
    def __init__(self, rid, start, end, capacity=10, travel_time=3):
        self.id = rid
        self.start = start
        self.end = end
        self.capacity = capacity
        self.travel_time = travel_time

        # Each element = [vehicle, remaining_time]
        self.queue = deque()

    def can_enter(self):
        return len(self.queue) < self.capacity

    def enter(self, vehicle):
        if self.can_enter():
            # Add vehicle with travel time countdown
            self.queue.append([vehicle, self.travel_time])
            return True
        return False

    def step(self):
        """
        Decrease travel time for all vehicles.
        Return the front vehicle ONLY if it's ready to leave.
        """
        if not self.queue:
            return None

        # Decrease time for all vehicles
        for item in self.queue:
            item[1] -= 1

        # Check if front vehicle is ready
        if self.queue[0][1] <= 0:
            return self.queue[0][0]

        return None

    def pop(self):
        """
        Remove and return the front vehicle (only when ready)
        """
        if self.queue:
            vehicle, _ = self.queue.popleft()
            return vehicle
        return None