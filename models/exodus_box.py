from ursina import Entity, color, Vec3
from levels.events import Event  
from levels.key_items import KeyItem

class ExodusBox(Entity):
    def __init__(self, position_ref, events, document):
        super().__init__(
            model="cube",
            color=color.olive,
            scale=Vec3(0.6, 0.4, 0.4),
            position=position_ref,
            collider="box"
            )

        self.y += 0.2
        self.events = events
        self.opened = False
        self.document = document
        self.document.enabled = False

    def interact(self, player):
        if self.opened:
            self.document.show_document()
            return
        self.events.flags.add(Event.EXODUS_BOX_OPEND)
        self.opened = True
        self.color=color.dark_gray
        player.key_items.add(KeyItem.KEY_PROLOG_EXIT)
        self.document.enabled = True
        self.document.show_document()
