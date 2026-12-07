

class Magazine():
    def __init__(self, quantity, max_ammo):
        self.quantity = quantity 
        self.max_ammo = max_ammo 

    def add_ammo(self, amount):
        if not self.is_full():
            if amount <= self.max_ammo:
                self.quantity += amount 
                self.print_quantity()

    def remove_ammo(self):
        if not self.is_empty():
            self.quantity -= 1
            self.print_quantity()

    def has_ammo(self):
        if self.quantity == 0:
            return False
        elif self.quantity > 0:
            return True

    def is_full(self):
        if self.quantity == self.max_ammo:
            return True

    def is_empty(self):
        if self.quantity == 0:
            return True

    def print_quantity(self):
        print(f"Ammo: {self.quantity}")

