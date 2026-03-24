from pydobot.dobot import MODE_PTP
import pydobot, time

PORT = "COM5"
device = pydobot.Dobot(port=PORT)
device.home()
device.speed(20, 20)   # smoother movement

# Hover height offset (mm)
HOVER_Z = 40
DWELL   = 1.0

# === PICK POSITIONS ===
pick_positions = {
    "A": (237.41, -67.42, -22.15, 0),
    "B": (230.60, -8.63, -22.15, 0),
    "C": (296.60, -60.63, -22.15, 0),
    "D": (289.58, -3.57, -22.15, 0),
}

# === DROP POSITIONS ===
drop_positions = {
    "A": (222.19, 75.39,-22.15, 0),
    "B": (219.04, 135.19, -22.15, 0),
    "C": (281.51, 79.77, -22.15, 0),
    "D": (279.33, 137.88, -22.15, 0),
}


# Home position
home_pos = (200.0, 0.0, 50.0, 0.0)

# === Helpers ===
def move_xyz(pos, mode=MODE_PTP.MOVJ_XYZ, delay=1.0):
    x, y, z, r = pos
    device.move_to(mode=int(mode), x=x, y=y, z=z, r=r)
    time.sleep(delay)

def pick_block(pos):
    # hover
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]))
    # descend
    move_xyz(pos, delay=1.5)
    device.grip(True)   # close gripper
    time.sleep(DWELL)
    # lift
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]), delay=1.5)

def place_block(pos):
    # hover
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]))
    # descend
    move_xyz(pos, delay=1.5)
    device.grip(False)  # open gripper
    time.sleep(DWELL)
    # lift
    move_xyz((pos[0], pos[1], pos[2] + HOVER_Z, pos[3]), delay=1.5)

def go_home():
    move_xyz(home_pos)

# === Main sequence ===
try:
    print("=== Gripper sequence start ===")
    go_home()

    # Forward pass (Pick → Drop)
    for key in ["A", "B", "C", "D"]:
        print(f"Forward: {key} (Pick → Drop)")
        pick_block(pick_positions[key])
        place_block(drop_positions[key])
        go_home()

    # Reverse pass (Drop → Pick)
    for key in ["A", "B", "C", "D"]:
        print(f"Reverse: {key} (Drop → Pick)")
        pick_block(drop_positions[key])
        place_block(pick_positions[key])
        go_home()

    print("=== Gripper sequence done ===")

except KeyboardInterrupt:
    print("Interrupted by user.")
finally:
    device.close()
