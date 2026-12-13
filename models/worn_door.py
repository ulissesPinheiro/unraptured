from ursina import * 
from levels.key_items import KeyItem 

class WornDoor(Entity):
    def __init__(self, position_ref, rotation_y, key_name, locked_text):
        super().__init__(
                model="assets/models/maps/worn_door.glb",
                position=position_ref,
                collider="box"
                )

        self.key_name = key_name
        self.locked_text = locked_text
        self.opened = False
        self.rotation_y = rotation_y

    def interact(self, player):
        if self.key_name in player.key_items:
            player.key_items.discard(KeyItem.KEY_PROLOG_EXIT)
            self.opened = True
            self.animate("rotation_y", self.rotation_y + 90, duration=1.5, curve=curve.out_quad)

        if not self.opened:
            Audio(f"assets/sounds/locked.ogg")
            print_on_screen(self.locked_text, position=(0, -0.4), origin=(0,0), duration=3)
        return

