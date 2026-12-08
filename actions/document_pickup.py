from ursina import *

class DocumentPickup(Entity):
    def __init__(self, position_ref, title, body, ui):
        super().__init__(
                model="quad", 
                scale=(0.21, 0.297), 
                rotation_x=90, 
                color=color.light_gray, 
                double_sided=True, 
                position=position_ref
        )

        self.y += 0.05
        self.ui = ui
        self.title = title
        self.body = body
        self.collider = BoxCollider(self, center=Vec3(0,0,0), size=Vec3(1.6, 1.6, 0.5))

    def interact(self, player):
        self.ui.show_document(self.title, self.body)

