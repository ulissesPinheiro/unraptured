from enum import Enum, auto
from ursina import *
from direct.actor.Actor import Actor

MODEL = "assets/models/cockroach.glb"
SIGHT_DISTANCE = 3
LOSE_DISTANCE = 4.5
ATTACK_RANGE = 1.0
SPEED = 1
DAMAGE = 15
MAX_HP = 2
WINDUP_TIME = 0.6
RECOVER_TIME = 0.8
STAGGER_TIME = 0.4


class RoachState(Enum):
    IDLE = auto()
    CHASE = auto()
    WINDUP = auto()
    RECOVER = auto()
    STAGGER = auto()
    DEAD = auto()


class Cockroach(Entity):
    def __init__(self, player_ref, position_ref):
        super().__init__(position=position_ref)
        self.player = player_ref

        self.actor = Actor(MODEL)
        self.actor.reparentTo(self)
        self.collider = "box"

        self.speed = SPEED
        self.hp = MAX_HP

        self.handlers = {
            RoachState.IDLE: self.update_idle,
            RoachState.CHASE: self.update_chase,
            RoachState.WINDUP: self.update_windup,
            RoachState.RECOVER: self.update_recover,
            RoachState.STAGGER: self.update_stagger,
        }

        self.state = None
        self.change_state(RoachState.IDLE)

    def change_state(self, new_state):
        self.state = new_state
        self.state_time = 0

        if new_state == RoachState.WINDUP:
            self.actor.setColorScale(1.6, 0.6, 0.6, 1)
        else:
            self.actor.setColorScale(1, 1, 1, 1)

        self.play_anim({RoachState.CHASE: "walk"}.get(new_state, "idle"))

    def play_anim(self, name):
        if self.actor.getCurrentAnim() == name:
            return
        try:
            self.actor.loop(name)
        except Exception:
            pass

    def update(self):
        if self.state == RoachState.DEAD:
            return

        if self.player.dead or self.player.frozen:
            if self.state != RoachState.IDLE:
                self.change_state(RoachState.IDLE)
            return

        self.state_time += time.dt
        dist = distance_xz(self.position, self.player.position)
        self.handlers[self.state](dist)

    def update_idle(self, dist):
        if dist < SIGHT_DISTANCE:
            self.change_state(RoachState.CHASE)

    def update_chase(self, dist):
        if dist > LOSE_DISTANCE:
            self.change_state(RoachState.IDLE)
        elif dist <= ATTACK_RANGE:
            self.change_state(RoachState.WINDUP)
        else:
            self.look_at_2d(self.player.position, axis="y")
            self.position += self.forward * self.speed * time.dt

    def update_windup(self, dist):
        self.look_at_2d(self.player.position, axis="y")
        if self.state_time >= WINDUP_TIME:
            if dist <= ATTACK_RANGE + 0.3:
                self.player.take_damage(DAMAGE)
            self.change_state(RoachState.RECOVER)

    def update_recover(self, dist):
        if self.state_time >= RECOVER_TIME:
            self.change_state(RoachState.CHASE)

    def update_stagger(self, dist):
        if self.state_time >= STAGGER_TIME:
            self.change_state(RoachState.CHASE)

    def take_damage(self, amount):
        if self.state == RoachState.DEAD:
            return
        self.hp -= amount
        if self.hp <= 0:
            self.die()
        else:
            self.change_state(RoachState.STAGGER)

    def die(self):
        self.change_state(RoachState.DEAD)
        try:
            self.actor.play("death")
        except Exception:
            pass
        self.collider = None
