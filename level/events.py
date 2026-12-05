from ursina import *


class Event():

    def __init__(self):
        super()

    def event_radio(self):
        print_on_screen('Radio: "...faltam trinta e um dias para o sétimo ano..."', position=(0, -0.4), origin=(0,0), duration=5)

    def event_tremor(self):
        camera.shake(duration=1.2, magnitude=0.1)
        print_on_screen("O chão tremeu. De novo.", position=(0, -0.4), origin=(0,0), duration=5)
    
    EVENTS = {
        "Event_Radio": event_radio,
        "Event_Tremor": event_tremor,
        }

    def active(self, name):

        event = self.EVENTS.get(name)

        if event is None:
            print(f"Evento não encontrado: {name}")
            return

        event(self)
