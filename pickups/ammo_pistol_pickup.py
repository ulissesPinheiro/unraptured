from ursina import *
from models.base.item import Item
import time as pytime


MODEL="cube"

class AmmoPistolPickup(Entity, Item):
    def __init__(self, position_ref, amount=8, slot=0, model_ref=MODEL):
        Entity.__init__(self,
                    model=model_ref,
                    position=position_ref,
                    color=color.yellow,
                    scale=0.2,
                    collider="box"
                )

        self.label = 'Ammo Pistol'
        self.name = 'Ammo Pistol'
        self.slot = slot
        self.amount = amount
        self.y += 0.5

    def update(self):
        self.rotation_y += 60 * time.dt

    def interact(self, player):
        if player.add_item_inventory(slot=self.slot, amount=self.amount):
            print_on_screen(f"Ammo {self.amount}", position=(0, -0.4), origin=(0,0), duration=5)
            destroy(self)
        else:
            print_on_screen(f"Nothing", position=(0, -0.4), origin=(0,0), duration=5)
