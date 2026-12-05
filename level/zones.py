class Zone:
    def __init__(self, name, center, half):
        self.name = name
        self.center = (center[0], center[1], center[2])
        self.half = (abs(half[0]), abs(half[1]), abs(half[2])) 
        self.inside = False

    def contains(self, point):
        for axes in range(3):
            distance = abs(point[axes] - self.center[axes])

            if distance > self.half[axes]:
                return False
        return True
