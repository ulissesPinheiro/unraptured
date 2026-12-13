from ursina import *
from models.base.document import Document
import time as pytime

MODEL_RUTH_DOCUMENT="quad"

class TatteredDocument(Entity, Document):
    def __init__(self, position_ref, title, body):
        Entity.__init__(
                self,
                model="quad", 
                scale=(0.21, 0.297), 
                rotation_x=90, 
                color=color.light_gray, 
                double_sided=True, 
                ignore_paused=True,
                position=position_ref,
        )

        Document.__init__(
                self,
                title=title,
                body=body
                )

        self.y += 0.02
        self.collider = BoxCollider(self, center=Vec3(0,0,0), size=Vec3(1.6, 1.6, 0.5))

        self.opened_at = 0
        self.closed_at = 0

        # ui
        self.doc_model = Entity(
                parent=camera.ui,
                model=MODEL_RUTH_DOCUMENT,
                scale=(0.95,0.8),
                color=color.black,
                z=-4,
                enabled=False
         )

        self.doc_title = Text(parent=camera.ui, text=title, origin=(0, 0), y=0.33, scale=1.4, z=-5, enabled=False)
        self.doc_body = Text(parent=camera.ui, text=body, origin=(-0.5, 0.5), x=-0.42, y=0.25, scale=1.4, z=-5, enabled=False)


    def interact(self, player):
        self.show_document()

    def show_document(self):
        self.reading = True
        self.doc_model.enabled = True
        self.doc_body.wordwrap = 50
        self.doc_title.enabled = True
        self.doc_body.enabled = True
        self.opened_at = pytime.time()
        application.pause()

    def close_document(self):
        self.reading = False
        self.doc_model.enabled = False
        self.doc_title.enabled = False
        self.doc_body.enabled = False
        self.closed_at = pytime.time()
        application.resume()

    def still_open(self):
        return self.reading or pytime.time() - self.closed_at < 0.2

    def input(self, key):
        if not self.reading:
            return
        if key in ("escape", "e") and pytime.time() - self.opened_at > 0.2:
            self.close_document()
