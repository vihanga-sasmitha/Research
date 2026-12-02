import bpy

scene = bpy.context.scene
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
print("Armature:", arm.name)
print("Frame range:", scene.frame_start, "to", scene.frame_end)
print("Scene FPS:", scene.render.fps)

# Find bone names regardless of prefix (e.g. "mixamorig:LeftFoot")
def find(name):
    for b in arm.pose.bones:
        if b.name.endswith(name):
            return b.name
    raise KeyError(name)

hip   = find("LeftUpLeg")
knee  = find("LeftLeg")
foot  = find("LeftFoot")

def world(bone_name, tail=False):
    pb = arm.pose.bones[bone_name]
    p = pb.tail if tail else pb.head
    return arm.matrix_world @ p

# Leg length at the first frame
scene.frame_set(scene.frame_start)
upper = (world(hip) - world(knee)).length
lower = (world(knee) - world(foot)).length
print(f"Leg length: {upper + lower:.3f}  (upper {upper:.3f}, lower {lower:.3f})")

# Foot height over the whole animation
heights = []
for f in range(scene.frame_start, scene.frame_end + 1):
    scene.frame_set(f)
    heights.append(world(foot).z)

print(f"Foot height min: {min(heights):.3f}  max: {max(heights):.3f}")