from ursina import Entity, Audio, camera, distance

class AmbientSound(Entity):
    def __init__(self, marker, position, radius , max_volume=1.0):
        super().__init__(position=position)
        self.radius = radius
        self.max_volume = max_volume

        self.audio = Audio(f"assets/sounds/{self.sound_file_from_marker(marker)}", loop=True, autoplay=True, volume=0)

        if self.audio.clip is None:
            print(f"[AmbientSound] not load")
            self.enabled = False

    def update(self):

        dist = distance(self.world_position, camera.world_position)

        volume = 1 - dist / self.radius
        volume = max(0, volume)
        self.audio.volume = volume ** 2 

        if volume == 0:
            return

        if dist > 0.01:
            direction = (self.world_position - camera.world_position).normalized()
            pan = camera.right.dot(direction)
            self.audio.balance = pan * 0.7

    def sound_file_from_marker(self, name):
        return name.split(".")[0].removeprefix("Sound_").lower()
