"""Scene-Locked: The Milo Animation Formula.

Writes the formula — a prompt template, workflow and tool chain for an
AI animation video of "Milo the Orange Cat and the Rain Lantern" — to
/output/entry.txt. The entry program is deterministic: the same text is
written on every run.
"""

import os

ENTRY = (
    "LOCK, reused verbatim in every scene prompt: Milo is a small orange "
    "tabby, amber eyes, cream belly, red scarf, same proportions every shot.\n"
    "ANCHOR: the lantern's glow (dim \u2192 flicker \u2192 full glow) drives "
    "each scene's light, grade, sound, camera.\n"
    "S1 Rainy street: Milo shelters under an awning. Wide, cool blue, dim. "
    "Sound: rain, thunder.\n"
    "S2 Alley: Milo follows a warm flicker. Tracking, teal, flicker. "
    "Sound: rain softens, hum begins.\n"
    "S3 Bridge: Milo crosses, lantern swinging. Low, mist, flicker. "
    "Sound: hum grows, rain fades.\n"
    "S4 Lighting: Milo lights the old paper lantern. Close-up, amber bloom, "
    "full glow. Sound: hum swells, rain stops.\n"
    "S5 Finale: the street glows gold. Crane, warm grade, full glow. "
    "Sound: gentle music, hum steady.\n"
    "WORKFLOW: 1) image model, seed locked, 1024x576 2) image-to-video, "
    "24fps, 5s, motion 0.3 3) upscale 1080p 4) cut on glow beats, amber LUT, "
    "rain -18dB, hum -12dB, music -20dB. Tools: Midjourney v7, Runway "
    "Gen-4, Topaz Video AI, DaVinci Resolve.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY.rstrip(chr(10)))} chars")


if __name__ == "__main__":
    main()
