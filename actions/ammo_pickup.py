from ursina import *
import time as pytime

class AmmoPickup(Entity):
    def __init__(self, position_ref, amount=8):
        super().__init__(
                model="cube",
                scale=0.2,
                color=color.yellow,
                collider="box",
                position=position_ref
        )
        self.y  += 0.5
        self.amount = amount


    def update(self):
        self.rotation_y += 60 * time.dt

    def interact(self, player):
        if player.add_item_inventory(0, self.amount):
            print_on_screen(f"OOohh {self.amount} ammo", position=(0, -0.4), origin=(0,0), duration=5)
            destroy(self)
        else:
            print_on_screen(f"Fuck trash", position=(0, -0.4), origin=(0,0), duration=5)
