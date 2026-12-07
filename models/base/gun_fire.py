
class GunFire():
    def __init__(self, magazine):

        self.magazine = magazine 
        self.chambered = False 


    def _feed(self):
        if self.magazine is not None and not self.magazine.is_empty():
            self.magazine.remove_ammo()
            self.chambered = True
        else:
            self.chambered = False

    def rack(self):
        self._feed()


    def shoot(self):
        if not self.chambered:
            return False
        
        self.chambered = False
        self._feed()
        return True
        

    def add_magazine(self, magazine):
        self.magazine = magazine

    def remove_magazine(self):
        bullets = self.get_quantity_magazine_bullets()
        self.magazine = None
        return bullets

    def has_bullet_chamber(self):
        return self.chambered
   
    def print_has_bullet_chamber(self):
        print(f"Bullet in chumber: {self.has_bullet_chamber()}")

    def get_quantity_magazine_bullets(self):
        return self.magazine.quantity if self.magazine else 0

    def print_quantity_magazine(self):
        self.magazine.print_quantity()

