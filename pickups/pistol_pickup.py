from ursina import *
from models.base.item import Item
from models.pistol import Pistol
from models.pistol_magazine import PistolMagazine
from key_map import KeyMap
import time as pytime


MODEL="cube"

class PistolPickup(Entity, Item):
    def __init__(self, position_ref):
        Entity.__init__(self,
                    model=Pistol.MODEL,
                    position=position_ref,
                    collider="box"
                )

        self.label = 'Weapon'
        self.name = 'Rusty Pistol'
        self.y += 0.5

    def update(self):
        self.rotation_y += 60 * time.dt

    def interact(self, player):
        pistol_magazine = PistolMagazine()
        pistol_magazine.add_ammo(amount=8)
        pistol = Pistol(pistol_magazine=pistol_magazine)
        player.equip_weapon(pistol)
        destroy(self)
