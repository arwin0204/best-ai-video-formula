#!/usr/bin/env python3
"""best-ai-video-formula: a compact, repeatable formula for AI animation video.

Writes the formula (prompt template, workflow, tool chain, settings, and
the three locks: character, sound, quality) applied scene by scene to the
example story "Milo the Orange Cat and the Rain Lantern" to
/output/entry.txt. Deterministic: stdlib only, no network, no clock, no
randomness.
"""

import os

ENTRY = """FORMULA LOCK-3: one character, one voice, one look, every scene.

CHARACTER SHEET (in every prompt): "Milo, orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D, warm light." Seed 4242 fixed. Same turnaround sheet in every generation; reject drift in scarf/eyes.

TEMPLATE: [SHEET] + [action] + [mood/light] + "9:16, 24fps, smooth motion, no shake, no text."

WORKFLOW: 1) Lock sheet+seed+ref. 2) Keyframes: Kling image. 3) Animate: Kling/Runway Gen-4, 5s clips, motion 5/10. 4) Sound: one ElevenLabs voice "Milo-warm" for all meows/lines; soft rain loop; gentle piano, same 80 BPM track. 5) Edit: CapCut, same LUT, same fade.

MILO: S1 rain walk, lantern unlit, rain SFX up, piano low. S2 lantern glows gold, rain turns to sparkles, warm meow, music swells. S3 friends under one big umbrella, shared light, piano resolves.

CARRY-OVER: each scene starts from the previous scene's last frame + same sheet, seed, voice, LUT. Drift? Regenerate that scene only — never change the sheet."""

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry length {len(text)} outside 1-{MAX_CHARS}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
