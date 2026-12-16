

class Magazine():
    def __init__(self, ammo_quantity, max_ammo):
        self.ammo_quantity = ammo_quantity 
        self.max_ammo = max_ammo 

    def add_ammo(self, amount):
        if not self.is_full():
            if amount <= self.max_ammo:
                self.ammo_quantity += amount 
                self.print_ammo_quantity()

    def remove_ammo(self):
        if not self.is_empty():
            self.ammo_quantity -= 1
            self.print_ammo_quantity()

    def has_ammo(self):
        if self.ammo_quantity == 0:
            return False
        elif self.ammo_quantity > 0:
            return True

    def is_full(self):
        if self.ammo_quantity == self.max_ammo:
            return True

    def is_empty(self):
        if self.ammo_quantity == 0:
            return True

    def print_ammo_quantity(self):
        print(f"Ammo: {self.ammo_quantity}")

