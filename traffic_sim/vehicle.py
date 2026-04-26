class Vehicle:
    def __init__(self, vid, start, destination, path):
        self.id = vid
        self.current_node = start
        self.destination = destination
        self.path = path  # list of junctions
        self.current_index = 0

        self.wait_time = 0

    def get_next_road(self):
        """
        Returns the next road the vehicle should take
        based on its path.
        """
        # If already at destination → stop
        if self.current_node == self.destination:
            return None

        # Check if path continues
        if self.current_index < len(self.path) - 1:
            next_node = self.path[self.current_index + 1]

            # find road from current_node → next_node
            for road in self.current_node.out_roads:
                if road.end == next_node:
                    # update position
                    self.current_index += 1
                    self.current_node = next_node
                    return road

        return None