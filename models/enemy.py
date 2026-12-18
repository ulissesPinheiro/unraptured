from enum import Enum, auto
from ursina import *
from direct.actor.Actor import Actor



class EnemyState(Enum):
    IDLE = auto()
    CHASE = auto()
    WINDUP = auto()
    RECOVER = auto()
    STAGGER = auto()
    DEAD = auto()


class Enemy(Entity):
    SIGHT_DISTANCE = 3
    LOSE_DISTANCE = 4.5
    ATTACK_RANGE = 1.0
    SPEED = 1
    DAMAGE = 15
    MAX_HP = 10 
    WINDUP_TIME = 0.6
    RECOVER_TIME = 0.8
    STAGGER_TIME = 0.4
    MODEL = None 

    def __init__(self,player_ref, position_ref):
        super().__init__(position=position_ref)
        self.player = player_ref
        self.actor = Actor(self.MODEL) 
        self.actor.reparentTo(self)
        self.collider = "box"

        self.speed = self.SPEED
        self.hp = self.MAX_HP

        self.handlers = {
            EnemyState.IDLE: self.update_idle,
            EnemyState.CHASE: self.update_chase,
            EnemyState.WINDUP: self.update_windup,
            EnemyState.RECOVER: self.update_recover,
            EnemyState.STAGGER: self.update_stagger,
        }

        self.state = None
        self.change_state(EnemyState.IDLE)

    def change_state(self, new_state):
        self.state = new_state
        self.state_time = 0

        if new_state == EnemyState.WINDUP:
            self.actor.setColorScale(1.6, 0.6, 0.6, 1)
        else:
            self.actor.setColorScale(1, 1, 1, 1)

        self.play_anim({EnemyState.CHASE: "walk"}.get(new_state, "idle"))

    def play_anim(self, name):
        if self.actor.getCurrentAnim() == name:
            return
        try:
            self.actor.loop(name)
        except Exception:
            pass

    def update(self):
        if self.state == EnemyState.DEAD:
            return

        if self.player.dead or self.player.frozen:
            if self.state != EnemyState.IDLE:
                self.change_state(EnemyState.IDLE)
            return

        self.state_time += time.dt
        dist = distance_xz(self.position, self.player.position)
        self.handlers[self.state](dist)

    def update_idle(self, dist):
        if dist < self.SIGHT_DISTANCE:
            self.change_state(EnemyState.CHASE)

    def update_chase(self, dist):
        if dist > self.LOSE_DISTANCE:
            self.change_state(EnemyState.IDLE)
        elif dist <= self.ATTACK_RANGE:
            self.change_state(EnemyState.WINDUP)
        else:
            self.look_at_2d(self.player.position, axis="y")
            self.position += self.forward * self.speed * time.dt

    def update_windup(self, dist):
        self.look_at_2d(self.player.position, axis="y")
        if self.state_time >= self.WINDUP_TIME:
            if dist <= self.ATTACK_RANGE + 0.3:
                self.player.take_damage(self.DAMAGE)
            self.change_state(EnemyState.RECOVER)

    def update_recover(self, dist):
        if self.state_time >= self.RECOVER_TIME:
            self.change_state(EnemyState.CHASE)

    def update_stagger(self, dist):
        if self.state_time >= self.STAGGER_TIME:
            self.change_state(EnemyState.CHASE)

    def take_damage(self, amount):
        if self.state == EnemyState.DEAD:
            return
        self.hp -= amount
        if self.hp <= 0:
            self.die()
        else:
            self.change_state(EnemyState.STAGGER)

    def die(self):
        self.change_state(EnemyState.DEAD)
        try:
            self.actor.play("death")
        except Exception:
            pass
        self.collider = None
