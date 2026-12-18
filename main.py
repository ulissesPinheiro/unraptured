from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from ursina.shaders import lit_with_shadows_shader
from models.cockroach import Cockroach
from models.ursula import Ursula
from models.tattered_document import TatteredDocument
from pickups.ammo_pistol_pickup import AmmoPistolPickup
from pickups.pistol_pickup import PistolPickup
from pickups.document_pickup import DocumentPickup
from models.pistol_magazine import PistolMagazine
from models.pistol import Pistol
from models.exodus_box import ExodusBox
from models.worn_door import WornDoor
from game_manager import GameManager
from ps1_render import PS1Renderer
from levels.zones import Zone
from levels.events import Event
from levels.texts import DOCUMENTS, DIALOGS
from levels.ambient_sound import AmbientSound
from levels.key_items import KeyItem 


app = Ursina()

window.borderless = True
window.fullscreen = True
window.vsync = True


window.color = color.black 
scene.fog_color = color.black
scene.fog_density = 0.12

AmbientLight(color=color.rgba(0.3,0.3,0.3,255))

ps1 = PS1Renderer(
        width = 320,
        height = 180
        )

# load maps assests
sewer = Entity(model="assets/models/maps/sewer.glb")

game = GameManager()

# load events
event = Event()


# load itens 
flashlight = SpotLight(
        parent=camera,
        position=(0,0,0),
        rotation=(0,0,0),
        color=color.rgba(1,1,1,0.3)
        )

flashlight.fov = 55
flashlight.range = 18
flashlight.enabled = True
render.setShaderAuto()

# player spwan
player_spawn = sewer.find("**/PlayerSpawn")

if player_spawn.isEmpty():
    raise RuntimeError("No spawn point")

player = Ursula(position_ref=player_spawn.getPos(render))

player.on_hurt = game.on_player_hurt
player.on_death = game.on_player_death

MARKER_TYPES = {
        "PlayerSpawn": "Spawn",
        "Checkpoint_": "Checkpoint",
        "Event_": "Event",
        "Roach_": "Roach",
        "Chagado": "Chagado",
        "AmmoSpawn": "Ammo",
        "Doc_": "Doc",
        "Sound_": "Sound",
        "BossGlimpse": "BossGlimpse",
        "ExodusBox": "Box",
        "Door_": "Door",
        "Pistol": "Pistol"
} 

markers = {}

for np in sewer.findAllMatches("**"):
    name = np.getName()
    for prefix, kind in MARKER_TYPES.items():
        if name.startswith(prefix):
            markers.setdefault(kind, []).append(
                    (name, np.getPos(render), np.getScale(render))
            )
            break

zones = []
documents = []
sounds = []
doors = []
enemies = []

# loading events and checkpoint
for kind in ("Event", "Checkpoint"):
    for name, pos, scale in markers.get(kind, []):
        zones.append(Zone(name, pos, scale))

# loading ammo
for name, pos, scale in markers.get("Ammo", []):
    AmmoPistolPickup(position_ref=pos)

# loading documents
for name, pos, scale in markers.get("Doc", []):
    title, body = DOCUMENTS.get(name, (name, "(Texto ainda não escrito)"))
    tattered_document = TatteredDocument(title=title, body=body) 
    DocumentPickup(position_ref=pos,document=tattered_document)
    documents.append(tattered_document)

# exodus box
for name, pos, scale in markers.get("Box", []):
    title, body = DOCUMENTS.get(name, (name, "(Documento da caixa não definido)"))
    tattered_document = TatteredDocument(title=title, body=body)
    documents.append(tattered_document)
    ExodusBox(position_ref=pos, events=event, document=tattered_document)

# loading sounds
for name, pos, scale in markers.get("Sound", []):
    sounds.append(AmbientSound(marker=name, position=pos, radius=scale.x))

#pistol
for name, pos, scale in markers.get("Pistol", []):
    PistolPickup(position_ref=pos)

# door
for name, pos, scale in markers.get("Door", []):
    heading = sewer.find(f"**/{name}").getH(render)
    doors.append(WornDoor(position_ref=pos, rotation_y=-heading, key_name=KeyItem.KEY_PROLOG_EXIT, locked_text=DIALOGS.get("Locked")))

# enemy
for name, pos, scale in markers.get("Roach", []):
    enemies.append(Cockroach(player, position_ref=pos))

sewer.flattenStrong()
sewer.collider = "mesh"

checkpoint_pos = player.getPos(render)
checkpoint_h = player.getH(render)

MIN_AMMO = 3

def save_checkpoint(zone_name):
    global checkpoint_pos, checkpoint_h
    checkpoint_pos = player.getPos(render)
    checkpoint_h = player.getH(render)
    print_on_screen("Progresso salvo.", position=(0,-0.4), origin=(0,0), duration=2)

def end_prologue():
    player.frozen = True
    for sound in sounds:
        if sound:
            sound.enabled = False
            sound.fade_out(duration=2)
    invoke(game.show_end_screen, delay=1.5)

event.on_end_prologue = end_prologue

def update():
    if player.dead or player.frozen:
        return

    player_actual_pos = player.getPos(render)

    for zone in zones:
        in_zone = zone.contains(player_actual_pos)
        if in_zone and not zone.inside:
            if zone.name.startswith("Event_"):
                event.active(zone.name) 
            elif zone.name.startswith("Checkpoint_"):
                save_checkpoint(zone.name)
        zone.inside = in_zone

def respawn():
    player.setPos(render, checkpoint_pos)
    player.setH(render, checkpoint_h)
    player.hp = 100
    player.dead = False

    mouse.locked = True

    gun = player.weapon_gun_fire
    in_magazine = gun.magazine.ammo_quantity if gun.magazine else 0

    total = in_magazine + player.inventory[0]

    if total < MIN_AMMO:
        player.inventory[0] += MIN_AMMO - total 

    print("Player respawn!")


game.on_restart = respawn

def input(key):
    if player.frozen:
        return
    if key == 'r':
        player.manual_rack()

    if key == 'p':
        print(f"Position player status: {player.position}")

    if key == 'q':
        print("Mag change")
        player.change_magazine()

    if key == 'c':
        print("Check chamber")
        player.check_chumber()

    if key == 'right mouse down':
        player.aim()

    if key == 'x':
        player.check_magazine()

    if key == "e":
        if not any(doc.still_open() for doc in documents):
            player.interact()

    if key == "right mouse down":
        player.aim()

    if key == "left mouse down":
        player.shoot()

    if key == "i":
        player.printInvetoryList()

    if key == "f1":
        ps1.toggle()

    if key == "f2":
       PS1Renderer.debug_regions() 

    if key == "k":
        player.take_damage(1000)

    if key == "z":
        player_pos = player.getPos(render)
        in_zone = [z.name for z in zones if z.contains(player_pos)]
        print(f"Urusula n {player_pos} -> zones: {in_zone}")
    
app.run()
