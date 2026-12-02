# Shared constants. Everyone in the team uses these.
FLOOR_Z = 0.0        # floor height in meters
FPS = 30
UNITS = "meters"

# Contact thresholds as fractions of leg length (character-independent)
HEIGHT_THRESH_RATIO = 0.05
SPEED_THRESH_RATIO = 0.10     # leg lengths per second

# Name of the rig's bones after we standardise (Mixamo naming without prefix)
LEG_BONES = {
    "left":  ["LeftUpLeg",  "LeftLeg",  "LeftFoot",  "LeftToeBase"],
    "right": ["RightUpLeg", "RightLeg", "RightFoot", "RightToeBase"],
}
HIPS = "Hips"