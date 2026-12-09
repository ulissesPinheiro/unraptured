from ursina import *
from models.base.document import Document

class DocumentPickup(Entity):
    def __init__(self, position_ref, title, body):
        super().__init__(
                model="quad", 
                scale=(0.21, 0.297), 
                rotation_x=90, 
                color=color.light_gray, 
                double_sided=True, 
                position=position_ref
        )

        self.y += 0.05
        self.collider = BoxCollider(self, center=Vec3(0,0,0), size=Vec3(1.6, 1.6, 0.5))
        self.document = Document(title, body)

    def interact(self, player):
        self.document.show_document()

