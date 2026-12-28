#!/usr/bin/env python3
"""
build_glb.py — Headless Blender CLI generator for parametric studio .glb assets.

Usage:
    blender --background --python scripts/build_glb.py -- \
      --preset monolith --out assets/3d/hero.glb --color "#E4E2D8" --roughness 0.32

Presets:
    monolith  Bevelled architectural slab (editorial / SaaS / architecture)
    pedestal  Cylindrical gallery plinth with chamfered lip (product showcase)
    torus     Sculptural smooth topological ring (deep-tech / science / AI)

Keep exported .glb files under 2 MB; follow up with `gltfpack` or Draco compression if needed.
"""
import argparse
import sys


def hex_to_rgba(hex_color: str):
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r = int(h[0:2], 16) / 255.0
    g = int(h[2:4], 16) / 255.0
    b = int(h[4:6], 16) / 255.0
    # Approximate sRGB -> linear
    return (r ** 2.2, g ** 2.2, b ** 2.2, 1.0)


def parse_args():
    argv = sys.argv
    argv = argv[argv.index("--") + 1:] if "--" in argv else []
    parser = argparse.ArgumentParser(description="Build a clean parametric .glb asset in Blender.")
    parser.add_argument("--preset", choices=["monolith", "pedestal", "torus"], default="torus")
    parser.add_argument("--out", default="assets/3d/hero.glb")
    parser.add_argument("--color", default="#E4E2D8")
    parser.add_argument("--metalness", type=float, default=0.18)
    parser.add_argument("--roughness", type=float, default=0.34)
    return parser.parse_args(argv)


def main():
    try:
        import bpy  # type: ignore
    except ImportError:
        print("Error: run this script inside Blender: blender --background --python scripts/build_glb.py -- --help")
        sys.exit(1)

    args = parse_args()
    bpy.ops.wm.read_factory_settings(use_empty=True)

    if args.preset == "monolith":
        bpy.ops.mesh.primitive_cube_add(size=2.0, location=(0, 0, 0))
        obj = bpy.context.active_object
        obj.scale = (0.72, 0.24, 1.25)
        bpy.ops.object.transform_apply(scale=True)
        mod = obj.modifiers.new(name="Bevel", type="BEVEL")
        mod.width = 0.045
        mod.segments = 5
    elif args.preset == "pedestal":
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=1.0, depth=0.75, location=(0, 0, 0))
        obj = bpy.context.active_object
        mod = obj.modifiers.new(name="Bevel", type="BEVEL")
        mod.width = 0.03
        mod.segments = 4
    else:
        bpy.ops.mesh.primitive_torus_add(
            major_radius=1.35,
            minor_radius=0.34,
            major_segments=96,
            minor_segments=32,
            location=(0, 0, 0),
        )
        obj = bpy.context.active_object

    bpy.ops.object.shade_smooth()

    mat = bpy.data.materials.new(name=f"Mat_{args.preset}")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = hex_to_rgba(args.color)
        bsdf.inputs["Metallic"].default_value = args.metalness
        bsdf.inputs["Roughness"].default_value = args.roughness
    obj.data.materials.append(mat)

    import os
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=args.out,
        export_format="GLB",
        export_apply=True,
        export_materials="EXPORT",
    )
    print(f"Exported {args.preset} -> {args.out}")


if __name__ == "__main__":
    main()
