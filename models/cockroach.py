from enum import Enum, auto
from ursina import *
from direct.actor.Actor import Actor
from models.enemy import Enemy



class Cockroach(Enemy):
   MODEL = "assets/models/cockroach.glb"
   MAX_HP = 10      # 2 tiros
   SPEED = 1
   DAMAGE = 15 
