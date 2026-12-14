"""Render selected evaluated geometry and sample front depths in a disposable Blender process."""
import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--object", action="append", default=[], help="Exact object name, repeatable")
    parser.add_argument("--collection", action="append", default=[], help="Include mesh and curve descendants")
    parser.add_argument("--out", type=Path, required=True, help="New directory for this revision")
    parser.add_argument("--front", choices=["X", "-X", "Y", "-Y"], default="-Y", help="Side facing viewer")
    parser.add_argument("--size", type=int, default=640, help="Square image width, 128 to 2048")
    parser.add_argument("--samples", type=int, default=17, help="Rays per row, 3 to 257")
    parser.add_argument("--rows", type=float, nargs="+", default=[0.25, 0.5, 0.75],
                        help="Fractions of height above base")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if not bpy.app.background:
        parser.error("Run in a separate background Blender process.")
    if not (args.object or args.collection):
        parser.error("Specify the parts to inspect.")
    if not 128 <= args.size <= 2048 or not 3 <= args.samples <= 257:
        parser.error("Invalid image size or sample count.")
    if len(args.rows) > 100 or not all(0 < h < 1 for h in args.rows):
        parser.error("Specify up to 100 rows strictly between 0 and 1.")
    return args


def snapshot(args):
    """Freeze evaluated faces in world space without inherited parenting, paint or modifiers."""
    layer = bpy.context.view_layer
    graph = bpy.context.evaluated_depsgraph_get()
    names = set(args.object)
    for name in args.collection:
        collection = bpy.data.collections[name]
        names.update(obj.name for obj in collection.all_objects
                     if obj.type in {"MESH", "CURVE", "SURFACE", "FONT"})
    if not names:
        raise ValueError("No mesh or curve objects found. Realize instances in a diagnostic copy.")
    meshes = {}
    for name in sorted(names):
        obj = layer.objects[name]
        if not obj.visible_get(view_layer=layer):
            raise ValueError(f"{name} is hidden in the active view layer.")
        evaluated = obj.evaluated_get(graph)
        mesh = bpy.data.meshes.new_from_object(evaluated)
        if not mesh or not mesh.polygons:
            raise ValueError(f"No evaluated faces on {name}. Check instance realization and curve bevel.")
        mesh.transform(evaluated.matrix_world)
        if evaluated.matrix_world.to_3x3().determinant() < 0:
            mesh.flip_normals()
        mesh.materials.clear()
        mesh.update()
        meshes[name] = mesh
    return meshes


def make_scene(meshes, size):
    scene = bpy.data.scenes.new("Shape review")
    bpy.context.window.scene = scene
    for name, mesh in meshes.items():
        copy = bpy.data.objects.new(name + " review", mesh)
        copy["source_name"] = name
        scene.collection.objects.link(copy)
    bpy.context.view_layer.update()
    bounds = [Vector(v) for obj in scene.objects for v in obj.bound_box]
    low = Vector(min(v[i] for v in bounds) for i in range(3))
    high = Vector(max(v[i] for v in bounds) for i in range(3))

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 4
    scene.cycles.max_bounces = 0
    scene.cycles.use_denoising = False
    scene.render.resolution_x = scene.render.resolution_y = size
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = True
    scene.world = bpy.data.worlds.new("Fill")
    scene.world.color = (0.6, 0.6, 0.6)
    return scene, (low + high) / 2, high - low


def depth_rows(scene, center, span, front, right, columns, heights):
    graph = bpy.context.evaluated_depsgraph_get()
    radius = abs(span.dot(front)) / 2
    offset = span.length
    rows = []
    for h in heights:
        start = center + front * (radius + offset) + Vector((0, 0, (h - 0.5) * span.z))
        depths, surfaces = [], []
        for x in columns:
            origin = start + right * x
            hit, point, _, _, obj, _ = scene.ray_cast(graph, origin, -front, distance=offset * 3)
            depths.append(round((origin - point).dot(front) - offset, 7) if hit else None)
            surfaces.append(obj["source_name"] if hit else None)
        rows.append({"height_fraction": h, "world_z": start.z, "depths": depths, "objects": surfaces})
    return rows


def render_views(scene, center, span, front, right, out):
    up = Vector((0, 0, 1))
    camera = bpy.data.objects.new("Review camera", bpy.data.cameras.new("Orthographic"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.clip_start = span.length * 0.01
    camera.data.clip_end = span.length * 6
    sun = bpy.data.objects.new("Key", bpy.data.lights.new("Key", "SUN"))
    sun.data.energy = 3
    scene.collection.objects.link(sun)
    views = {
        "front": front, "left_oblique": front - right + 0.45 * up,
        "right_oblique": front + right + 0.45 * up, "side": right, "top": up,
    }
    for name, direction in views.items():
        direction = direction.normalized()
        camera.location = center + direction * (span.length * 2)
        rotation = (-direction).to_track_quat("-Z", "Y")
        if name == "top":
            rotation = right.to_track_quat("X", "Z")
        camera.rotation_euler = rotation.to_euler()
        x, y = rotation @ Vector((1, 0, 0)), rotation @ Vector((0, 1, 0))
        camera.data.ortho_scale = 1.12 * max(sum(abs(a * b) for a, b in zip(axis, span))
                                             for axis in (x, y))
        sun.rotation_euler = (-direction + 0.7 * x - y).to_track_quat("-Z", "Y").to_euler()
        output = out / (name + ".png")
        scene.render.filepath = str(output)
        bpy.ops.render.render(write_still=True, scene=scene.name)
        if not output.is_file():
            raise RuntimeError(f"Render failed for {name}")


def main():
    args = arguments()
    out = args.out.resolve()
    if out.exists():
        raise FileExistsError(f"Use a new output directory for each run. Found {out}")
    source = bpy.context.scene
    meshes = snapshot(args)
    scene, center, span = make_scene(meshes, args.size)
    front = Vector((1, 0, 0) if args.front.endswith("X") else (0, 1, 0))
    if args.front.startswith("-"):
        front.negate()
    right = Vector((0, 0, 1)).cross(front)
    width = abs(span.dot(right))
    columns = [width * ((i + 0.5) / args.samples - 0.5) for i in range(args.samples)]
    report = {
        "source": bpy.data.filepath, "frame": source.frame_current,
        "faces": {name: len(mesh.polygons) for name, mesh in meshes.items()},
        "front": args.front, "center_xyz": list(center), "span_xyz": list(span),
        "width": width, "height": span.z, "thickness": abs(span.dot(front)),
        "right_offsets_from_center": columns,
        "rows": depth_rows(scene, center, span, front, right, columns, args.rows),
    }
    out.mkdir(parents=True)
    render_views(scene, center, span, front, right, out)
    (out / "depth.json").write_text(json.dumps(report, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
