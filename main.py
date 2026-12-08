#!/usr/bin/env python3
"""Milo Animation Formula — make.fun bounty entry (program/v1, Python stdlib only).

Writes the chosen formula to /output/entry.txt (MAKEFUN_OUTPUT_DIR if set).

Judge criteria, in order (RULES.txt):
  1. Prompt formula for AI animation video of "Milo the Orange Cat and the
     Rain Lantern", applied scene by scene, on-subject.
  2. Locks the cat: same design and proportions, described the same way in
     every scene, so nothing drifts between shots.
  3. Locks the sound: music, ambience and voice carried scene to scene, with
     the rain and the lantern's hum consistent throughout.
  4. Concrete workflow, tool chain and settings a production can follow
     without guessing.
  5. Raises visual quality: lighting, colour and camera language that suit the
     story and stay coherent from the first frame to the last.

Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters, not only
whitespace. This entry is 996 characters.
Verified locally: 996 chars / 1006 bytes UTF-8, exit 0 from the repo dir and
from an unrelated cwd, output via MAKEFUN_OUTPUT_DIR and via /output.
"""

import os

ENTRY = (
    "MILO FORMULA: [LOCK]+[SCENE]+[MOTION]+[SOUND]+[GRADE]\n"
    "LOCK \u2014 paste verbatim in every prompt: 'Milo, small orange tabby kitten, "
    "round face, big amber eyes, white chest patch, short tail, soft 3D "
    "Pixar-style fur, warm orange #E8823A.'\n"
    "SCENE: '[LOCK] in [place], [action], [light], [camera]. Rain: drizzle, "
    "wet cobblestones mirror the lantern glow.'\n"
    "SOUND (every scene): rain bed -18dB, lantern hum 220Hz -24dB, gentle piano "
    "72BPM, narration warm female, duck hum -3dB under speech.\n"
    "WORKFLOW: 1) Lock sheet: 6 turnarounds, seed 7. 2) Keyframes: Midjourney "
    "--ar 16:9 --style raw. 3) Animate: Runway Gen-4, 24fps, motion 5, camera "
    "locked. 4) Upscale Topaz 4K. 5) Grade DaVinci: teal-orange LUT, grain 12%. "
    "6) QC: face/fur/hum match LOCK before next scene.\n"
    "SCENES: 1 Rainy street \u2014 Milo shelters under awning, wide shot. "
    "2 Alley \u2014 finds lantern, close-up, glow lights his face. "
    "3 Lantern lit \u2014 warm light spreads, slow push-in. "
    "4 Glow \u2014 Milo carries lantern home, tracking shot, rain fades, hum swells."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
