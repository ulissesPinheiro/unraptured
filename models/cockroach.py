from ursina import *
from direct.actor.Actor import Actor
import time as pytime

MODEL = "assets/models/cockroach.glb"
DISTANCE_SIGHT = 3
SPEED = 1
DAMAGE = 1
MAX_HP = 10 

class Cockroach(Entity):
    def __init__(self, player_ref, position_ref):
        super().__init__(
                         position=position_ref,
                         )

        self.player = player_ref


        self.actor = Actor(MODEL) 
        self.actor.reparentTo(self)
        self.collider = "box" 
        self.distance_sight = DISTANCE_SIGHT
        self.speed = SPEED
        self.hp = MAX_HP 
        self.attack_damage = DAMAGE

        try:
           self.actor.loop('idle') 
        except Exception as e:
            print(f'Aviso de animacao: {e}')

    def update(self):
        if self.hp <= 0:
            return

        dist = distance_xz(self.position, self.player.position)

        if dist < self.distance_sight and dist >= 1.0:
            self.look_at_2d(self.player.position, axis='y')
            self.position += self.forward * self.speed * time.dt
            
            if self.actor.getCurrentAnim() != 'walk':
                try:
                    self.actor.loop('walk')
                except:
                    pass
            elif dist > self.distance_sight:
                if self.actor.getCurrentAnim() != 'idle':
                    try:
                        self.actor.loop('idle')
                    except:
                        pass

    def take_damage(self, amount):
        self.hp -= amount

        print(f"Enemy take damage! HP actual: {self.hp}")

        if self.hp <= 0:
            print("Enemy die")
            
            try:
                self.actor.play('death')
            except:
                pass

            self.collider = None

