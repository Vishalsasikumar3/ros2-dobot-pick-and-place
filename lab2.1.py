from pydobot.dobot import MODE_PTP
import pydobot, time

PORT = "COM5"
device = pydobot.Dobot(port=PORT)
device.home()
device.speed(200, 200)   # slower = smoother

# Hover height offset (mm)
HOVER_Z = 40   # slightly higher safety approach
DWELL   = 1.0  # wait after suction toggle

# === PICK POSITIONS ===
pick_positions = {
    "A": (237.41, -67.42, -45.77, 0),
    "B": (230.60, -8.63, -45.49, 0),
    "C": (296.60, -60.63, -49.27, 0),
    "D": (289.58, -3.57, -48.35, 0),
}

# === DROP POSITIONS ===
drop_positions = {
    "A": (222.19, 75.39, -46.31, 0),
    "B": (219.04, 135.19, -46.46, 0),
    "C": (281.51, 79.77, -46.59, 0),
    "D": (279.33, 137.88, -49.13, 0),
}

# Home position
home_pos = (200.0, 0.0, 50.0, 0.0)

# === Helper functions ===
def move_xyz(pos, mode=MODE_PTP.MOVJ_XYZ, delay=1.0):
    x, y, z, r = pos
    device.move_to(mode=int(mode), x=x, y=y, z=z, r=r)
    time.sleep(delay)

def pick_block(pos):
    # approach from above
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]))
    # descend
    move_xyz(pos, delay=1.5)
    device.suck(True)
    time.sleep(DWELL)
    # lift smoothly
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]), delay=1.5)

def place_block(pos):
    # approach from above
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]))
    # descend slowly to placement
    move_xyz(pos, delay=1.5)
    device.suck(False)
    time.sleep(DWELL)   # allow block to settle
    # lift back smoothly
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]), delay=1.5)

# === Main sequence ===
try:
    # Forward: Pick → Drop
    for key in ["A", "B", "C", "D"]:
        print(f"Forward: {key} (Pick → Drop)")
        pick_block(pick_positions[key])
        place_block(drop_positions[key])
        move_xyz(home_pos, delay=1.5)

    # Reverse: Drop → Pick
    for key in ["A", "B", "C", "D"]:
        print(f"Reverse: {key} (Drop → Pick)")
        pick_block(drop_positions[key])
        place_block(pick_positions[key])
        move_xyz(home_pos, delay=1.5)

finally:
    device.close()
    print("Smooth forward + reverse pick-and-place completed.")
