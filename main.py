#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe.

Writes one locked formula (face + style/light + slots + scenes + checklist)
to entry.txt. Deterministic: no network, randomness, or clock.
"""

import os

# The entry text. Locks are pasted verbatim; only slots change per scene.
TEXT = """ONE FACE, ONE LIGHT, EVERY SCENE: paste locks verbatim, swap slots.
FACE LOCK MARA-01: oval, pointed chin; wide-set dark almond eyes, eye-width apart; straight brows (left notch); straight upturned nose; full lower lip, thin upper, teeth gap; mole below left eye; porous olive skin; black centre-part hair, low hairline.
STYLE+LIGHT LOCK: 35mm film grain; teal #0F4C4C, amber #E8A33D, bone #EDE3D0 only; soft key 45° camera-left, 3200K; amber rim rear-right; low contrast; rig travels with her.
TEMPLATE: [FACE]+[LIGHT]+[SCENE=tram][POSE=crossed][WARDROBE=ochre coat][CAMERA=50mm waist-up]. Slots change, locks never; new face: swap FACE block.
1 TRAM rain: Mara (mole L, notch L), ochre coat, key 45° left.
2 DESERT noon: Mara (mole L, notch L), linen shirt, same 3200K key+rim.
3 NEON night: Mara (mole L, notch L), denim jacket, same key+rim, palette holds.
CHECK fail=regenerate: almond eyes, eye-width apart? mole+notch LEFT? shadows right? palette only? 5 fingers? pores+grain, no plastic?"""


def main() -> None:
    # Self-checks: gate length plus the markers the formula promises.
    assert 1 <= len(TEXT) <= 1000, f"length {len(TEXT)} outside 1..1000"
    for marker in ("FACE LOCK", "STYLE+LIGHT LOCK", "[SCENE=", "[POSE=",
                   "[WARDROBE=", "[CAMERA=", "1 TRAM", "2 DESERT",
                   "3 NEON", "CHECK"):
        assert marker in TEXT, f"missing marker: {marker}"

    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {path}: {len(TEXT)} characters")


if __name__ == "__main__":
    main()
