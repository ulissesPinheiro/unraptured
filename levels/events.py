from ursina import *


class Event():
    EXODUS_BOX_OPEND="exodus_box_opend"
    def __init__(self):
        self.events = {
            "Event_Radio": self.event_radio,
            "Event_Tremor": self.event_tremor,
            "Event_BossGlimpse" : self.event_boss_glimpse,
            "Event_CollapseClues": self.event_collapse_clues,
            "Event_StreetBlocked": self.event_street_blocked,
            "Event_EndPrologue": self.event_end_prologue,
        }
        self.done = set()
        self.flags = set()
        self.on_end_prologue = None

    def event_radio(self):
        print_on_screen('Radio: "...faltam trinta e um dias para o sétimo ano..."', position=(0, -0.4), origin=(0,0), duration=5)
        return True

    def event_tremor(self):
        camera.shake(duration=1.2, magnitude=0.1)
        print_on_screen("O chão tremeu. De novo.", position=(0, -0.4), origin=(0,0), duration=5)

    def event_boss_glimpse(self):
        if self.EXODUS_BOX_OPEND not in self.flags:
            return False
        print_on_screen("(um vulto enorme no fundo da galeria)", position=(0, -0.4), origin=(0,0), duration=5)
        return True

    def event_collapse_clues(self):
        print_on_screen("Quem ou o que fez isso?", position=(0, -0.4), origin=(0,0), duration=5)

    def event_street_blocked(self):
        print_on_screen("Não tem como sair ...preciso achar outro caminho", position=(0, -0.4), origin=(0,0), duration=5)
   
    def event_end_prologue(self):
        print_on_screen("Preciso achar a cura.", position=(0, -0.4), origin=(0,0), duration=5)
        if self.on_end_prologue:
            self.on_end_prologue()
        return True

    def active(self, name):
        if name in self.done:
            return

        event = self.events.get(name)

        if event is None:
            print(f"Evento não encontrado: {name}")
            return

        done = event()
        if done:
            self.done.add(name)
