#!/usr/bin/env python3
"""Print a reusable same-face AI image recipe and save it to entry.txt."""
import os
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE: LOCK THE PERSON, SWAP THE SCENE
1) IDENTITY LOCK - write once, paste verbatim, never paraphrase:
   "[Name], [age], [face shape], [skin tone + one permanent mark], [eye shape/color], [nose], [hair color/length/parting], [signature trait]"
   Example: "Maya, 28, oval face, warm tan skin, small mole on left cheek, almond dark-brown eyes, straight nose, black shoulder-length hair with left parting, slight gap-tooth smile"
2) MASTER FORMULA - fill only the bracketed slots:
   "Photorealistic portrait of {IDENTITY LOCK}, wearing {OUTFIT}, {POSE + EXPRESSION}, in {SCENE}, {LIGHTING}, shot on 85mm lens at f/2.8, shallow depth of field, natural skin texture, ultra-detailed"
   Slots: OUTFIT="red raincoat" | POSE="looking over shoulder, calm smile" | SCENE="rainy Tokyo alley at dusk" | LIGHTING="soft neon rim light"
3) NEGATIVE PROMPT (every generation):
   "different person, changed face, deformed hands, extra fingers, plastic skin, cartoon, blurry, distorted eyes, duplicate face"
4) SETTINGS THAT HOLD THE FACE:
   - Reuse one clear front-facing reference photo: Midjourney --cref <url> --cw 80-100; Stable Diffusion IP-Adapter FaceID / InstantID at 0.7-0.85; keep the same seed family.
   - Keep slot order, lens and style words identical; change ONE slot per batch, generate 4, keep the closest face as the next reference.
   - If the face drifts: raise character weight before adding adjectives - more words fight the lock, weight enforces it.
   - Crop the reference to head-and-shoulders, fix aspect ratio (4:5 portrait works well), and avoid hats/sunglasses in early batches - they hide the anchors you are trying to teach.
5) 60-SECOND TEST: generate the same lock in 3 scenes (cafe, beach, office). If a stranger would say "same woman, different day" for all three, save that exact prompt + seed + reference as your character sheet and reuse it forever.
Rule of thumb: identity is copy-paste, creativity is slot-filling. Edit the scene all you want; never edit the lock.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
