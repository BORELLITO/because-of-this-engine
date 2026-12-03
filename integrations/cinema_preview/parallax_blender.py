"""Manual, third-party-free Blender adapter for a 2.5D editorial shot.

Foreground and subject must be registered RGBA cutouts; the background needs
a clean plate. Only supplied local pixels are used. This is not an editor,
a rights check, or an approval. Run from Blender in the background.
"""
import argparse
import math
import sys
from pathlib import Path

import bpy


def parse():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("background", "subject", "foreground", "output"):
        p.add_argument("--" + name, type=Path, required=True)
    p.add_argument("--frames", type=int, default=72)
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--height", type=int, default=1080)
    p.add_argument("--travel", type=float, default=.14, help="Camera travel in scene units")
    p.add_argument("--samples", type=int, default=4)
    p.add_argument("--render", action="store_true", help="Export a PNG sequence")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if (not 2 <= args.frames <= 360 or not 160 <= args.width <= 1920
            or not 90 <= args.height <= 1080 or not 1 <= args.samples <= 32
            or not math.isfinite(args.travel) or not 0 < abs(args.travel) <= .5
            or abs(args.width / args.height - 16 / 9) > .01):
        p.error("require 16:9, 2–360 frames, 1–32 samples and bounded nonzero camera travel")
    for name in ("background", "subject", "foreground"):
        q = getattr(args, name)
        if not q.is_file() or q.suffix.lower() != ".png":
            p.error(f"{name} must be a local PNG")
        with q.open("rb") as h:
            header = h.read(26)
        if (len(header) != 26 or header[:8] != b"\x89PNG\r\n\x1a\n"
                or header[12:16] != b"IHDR"):
            p.error(f"{name} must contain a valid PNG header")
        if name != "background" and header[25] != 6:
            p.error(f"{name} must be an RGBA PNG with alpha")
    return args


def plane(name, image, distance, half_angle, ratio):
    # All planes share one registration at the start, but their screen-space
    # velocities diverge naturally when the camera translates.
    half_x = distance * math.tan(half_angle) * 1.10
    half_y = half_x / ratio
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(-half_x, -half_y, -distance), (half_x, -half_y, -distance),
                     (half_x, half_y, -distance), (-half_x, half_y, -distance)], [], [(0,1,2,3)])
    uv = mesh.uv_layers.new().data
    for i, xy in enumerate(((0,0),(1,0),(1,1),(0,1))):
        uv[i].uv = xy
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    tex = nodes.new("ShaderNodeTexImage"); tex.image = image; tex.extension = "CLIP"
    uv_node = nodes.new("ShaderNodeTexCoord")
    emission = nodes.new("ShaderNodeEmission")
    alpha = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    out = nodes.new("ShaderNodeOutputMaterial")
    links.new(uv_node.outputs["UV"], tex.inputs["Vector"])
    links.new(tex.outputs["Color"], emission.inputs["Color"])
    links.new(tex.outputs["Alpha"], mix.inputs[0])
    links.new(alpha.outputs[0], mix.inputs[1])
    links.new(emission.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], out.inputs["Surface"])
    obj.data.materials.append(mat)


def main():
    args = parse()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = args.samples
    scene.cycles.use_denoising = False
    scene.render.threads_mode = "FIXED"
    scene.render.threads = 4
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x, scene.render.resolution_y = args.width, args.height
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start, scene.frame_end = 1, args.frames
    scene.render.image_settings.file_format = "PNG"
    camera = bpy.data.objects.new("Parallax Camera", bpy.data.cameras.new("Editorial lens"))
    bpy.context.collection.objects.link(camera)
    scene.camera = camera
    camera.data.lens = 35
    camera.data.sensor_fit = "HORIZONTAL"
    half_angle = math.atan(camera.data.sensor_width / (2 * camera.data.lens))
    ratio = args.width / args.height
    dims = set()
    for name, distance in (("background", 7), ("subject", 4), ("foreground", 2.5)):
        image = bpy.data.images.load(str(getattr(args, name).resolve()), check_existing=False)
        if not image.size[0] or abs(image.size[0] / image.size[1] - ratio) > .01:
            raise ValueError(f"{name} must share the 16:9 registration")
        if name != "background" and image.channels != 4:
            raise ValueError(f"{name} requires alpha")
        dims.add(tuple(image.size))
        image.pack()
        plane(name, image, distance, half_angle, ratio)
    if len(dims) != 1:
        raise ValueError("all input PNGs must share pixel dimensions")
    camera.location.x = 0
    camera.keyframe_insert(data_path="location", frame=1)
    camera.location.x = args.travel
    camera.keyframe_insert(data_path="location", frame=args.frames)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    scene.frame_set(1)
    scene.render.filepath = str(output / "frame_")
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "shot.blend"))
    if args.render:
        bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main()
