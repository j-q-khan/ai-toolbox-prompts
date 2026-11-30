# cable_clip.py: a snap-in desk cable clip for three cables, for CadQuery 2.8.
# Every size is in millimetres. Change a number, save, and run the file again.
# Written from CadQuery's docs (checked 2026-11-29), not run for the video.
# Run it with Python 3.11 to 3.14 inside your virtual environment:
#   Windows: .venv\Scripts\python cable_clip.py
#   Mac:     .venv/bin/python cable_clip.py
import cadquery as cq

# The sizes: change any of these and run the file again
cable = 6.5           # cable diameter, plus 0.5 mm of room
gap = cable - 1.5     # the opening each cable squeezes through
slots = 3             # how many cables
pitch = 15.0          # distance between cable centres
length = 70.0         # left to right
depth = 20.0          # front to back
height = 12.0         # bottom to top
corner = 3.0          # radius of the rounded upright corners
screw = 3.5           # screw hole diameter
head = 7.0            # counterbore diameter, for the screw head
head_depth = 3.0      # how deep the screw head sits
screw_inset = 7.5     # screw hole centre, measured in from each end

# The block: rounded upright corners, and a counterbored screw hole at each end
x_screw = length / 2 - screw_inset
clip = (
    cq.Workplane("XY")
    .box(length, depth, height)
    .edges("|Z")
    .fillet(corner)
    .faces(">Z")
    .workplane()
    .pushPoints([(-x_screw, 0), (x_screw, 0)])
    .cboreHole(screw, head, head_depth)
)

# Where the cables go, centred left to right (for 3 slots: -15, 0 and 15)
xs = [(i - (slots - 1) / 2) * pitch for i in range(slots)]

# Round channels, front to back. The top of each one sits 1 mm below the top face.
channel_z = height / 2 - cable / 2 - 1.0
channels = (
    cq.Workplane("XZ")
    .pushPoints([(x, channel_z) for x in xs])
    .circle(cable / 2)
    .extrude(depth, both=True)
)

# A slot from the middle up through the top, narrower than the cable, so it snaps in
openings = (
    cq.Workplane("XY")
    .pushPoints([(x, 0) for x in xs])
    .rect(gap, depth + 2)
    .extrude(height)
)

result = clip.cut(channels).cut(openings)

if __name__ == "__main__":
    # Run with Python: save both files next to this script
    # Curves look blocky in the slicer? Use a smaller tolerance (default 0.1),
    # like result.export("cable_clip.stl", tolerance=0.05): smoother, bigger file.
    result.export("cable_clip.stl")     # the mesh your slicer prints from
    result.export("cable_clip.step")    # the exact shape, for other CAD apps
    print("Saved cable_clip.stl and cable_clip.step")
elif "show_object" in globals():
    # Opened in CQ-editor: show only the finished clip
    show_object(result)
