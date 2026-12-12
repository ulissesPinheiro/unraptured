from ursina import *
import time as pytime

class Document(Entity):
    def __init__(self, title, body):
        super().__init__(
                parent=camera.ui, 
                model="quad",
                scale=(0.95, 0.8),
                color=color.black,
                z=-4,
                enabled=False,
                ignore_paused=True,
        )

        self.title = title
        self.body = body 
        self.reading = False
        self.opened_at = 0
        self.closed_at = 0

        # ui
        self.doc_title = Text(parent=camera.ui, text=title, origin=(0, 0), y=0.33, scale=1.4, z=-5, enabled=False)
        self.doc_body = Text(parent=camera.ui, text=body, origin=(-0.5, 0.5), x=-0.42, y=0.25, scale=1.4, z=-5, enabled=False)

    def show_document(self):
        self.reading = True
        self.doc_body.wordwrap = 50
        self.doc_title.enabled = True
        self.doc_body.enabled = True
        self.enabled = True
        self.opened_at = pytime.time()
        application.pause()

    def close_document(self):
        self.reading = False
        self.doc_title.enabled = False
        self.doc_body.enabled = False
        self.enabled = False
        self.closed_at = pytime.time()
        application.resume()

    def still_open(self):
        return self.reading or pytime.time() - self.closed_at < 0.2

    def input(self, key):
        if key in ("escape", "e") and pytime.time() - self.opened_at > 0.2:
            self.close_document()
