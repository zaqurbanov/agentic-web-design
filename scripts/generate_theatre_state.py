#!/usr/bin/env python3
"""
generate_theatre_state.py — Emit a valid Theatre.js `state.json` scroll-camera timeline.

Usage:
    python3 scripts/generate_theatre_state.py --out assets/theatre/state.json
    python3 scripts/generate_theatre_state.py --out assets/theatre/state.json --duration 4.0

Open your page with `?studio=1` to inspect/tweak keyframes visually in Theatre.js Studio,
then click Export to overwrite `state.json` with zero code changes.
"""
import argparse
import json
import os


def keyframe(kf_id: str, position: float, value: float, handles=None):
    if handles is None:
        handles = [0.65, 0.0, 0.35, 1.0]
    return {
        "id": kf_id,
        "position": round(position, 4),
        "connectedRight": True,
        "handles": handles,
        "value": round(value, 4),
        "type": "bezier",
    }


def make_track(track_id: str, points):
    return {
        "type": "BasicKeyframedTrack",
        "__debugName": track_id,
        "keyframes": [keyframe(f"{track_id}_{i}", pos, val) for i, (pos, val) in enumerate(points)],
    }


def build_state(project_id: str, sheet_id: str, duration: float, camera_stops):
    xs = [(t * duration, s["pos"][0]) for t, s in camera_stops]
    ys = [(t * duration, s["pos"][1]) for t, s in camera_stops]
    zs = [(t * duration, s["pos"][2]) for t, s in camera_stops]
    rxs = [(t * duration, s["rot"][0]) for t, s in camera_stops]
    rys = [(t * duration, s["rot"][1]) for t, s in camera_stops]
    fovs = [(t * duration, s["fov"]) for t, s in camera_stops]

    return {
        "sheetsById": {
            sheet_id: {
                "staticOverrides": {"byObject": {}},
                "sequence": {
                    "subUnitsPerUnit": 30,
                    "length": duration,
                    "type": "PositionalSequence",
                    "tracksByObject": {
                        "Camera": {
                            "trackData": {
                                "pos_x": make_track("pos_x", xs),
                                "pos_y": make_track("pos_y", ys),
                                "pos_z": make_track("pos_z", zs),
                                "rot_x": make_track("rot_x", rxs),
                                "rot_y": make_track("rot_y", rys),
                                "fov": make_track("fov", fovs),
                            },
                            "trackIdByPropPath": {
                                '["position","x"]': "pos_x",
                                '["position","y"]': "pos_y",
                                '["position","z"]': "pos_z",
                                '["rotation","x"]': "rot_x",
                                '["rotation","y"]': "rot_y",
                                '["fov"]': "fov",
                            },
                        }
                    },
                },
            }
        },
        "definitionVersion": "0.4.0",
        "revisionHistory": [f"generated-by-agentic-web-design:{project_id}"],
    }


DEFAULT_STOPS = [
    (0.00, {"pos": [0.0, 0.35, 8.4], "rot": [0.00, 0.00], "fov": 48}),
    (0.33, {"pos": [1.2, 0.65, 7.6], "rot": [-0.14, 0.35], "fov": 45}),
    (0.66, {"pos": [-0.9, 0.25, 6.9], "rot": [0.12, -0.42], "fov": 42}),
    (1.00, {"pos": [0.0, 0.15, 6.2], "rot": [0.00, 0.00], "fov": 40}),
]


def main():
    parser = argparse.ArgumentParser(description="Generate a Theatre.js scroll-camera state.json.")
    parser.add_argument("--project", default="HeroScene")
    parser.add_argument("--sheet", default="ScrollCamera")
    parser.add_argument("--duration", type=float, default=4.0)
    parser.add_argument("--out", default="assets/theatre/state.json")
    args = parser.parse_args()

    state = build_state(args.project, args.sheet, args.duration, DEFAULT_STOPS)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
    print(f"Wrote Theatre.js state -> {args.out} ({len(DEFAULT_STOPS)} camera stops)")


if __name__ == "__main__":
    main()
