from ursina import *
from models.base.document import Document
import time as pytime


class DocumentPickup(Entity):
    def __init__(self, position_ref, document):
        super().__init__(
                self,
                model=document.MODEL_DOCUMENT, 
                scale=(0.21, 0.297), 
                rotation_x=90, 
                color=color.light_gray, 
                double_sided=True, 
                ignore_paused=True,
                position=position_ref,
        )
        self.document = document 

        self.y += 0.02
        self.collider = BoxCollider(self, center=Vec3(0,0,0), size=Vec3(1.6, 1.6, 0.5))

    def interact(self, player):
        self.document.show_document()


