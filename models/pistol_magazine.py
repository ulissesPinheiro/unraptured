from models.base.magazine import Magazine

MAX_AMMO = 8

class PistolMagazine(Magazine):
    def __init__(self):
        super().__init__(
                    ammo_quantity = 0,
                    max_ammo = MAX_AMMO
                )
