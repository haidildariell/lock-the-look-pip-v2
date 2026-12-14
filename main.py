import os

ENTRY = (
    "PIP LOCK: same fox, same voice. Pip, 3-head-tall fox courier, cream muzzle, "
    "notched left ear, amber eyes, teal hoodie #0E7C7B, mustard scarf, brown satchel, "
    "flat 2D storybook. 1) Sheet front, side, back + 6 expressions; anchors fixed: "
    "face, fur, notch, eyes, outfit, palette, proportions. 2) Template: character + "
    "action + camera + lighting + style + negative (no new outfit, no style drift); "
    "35mm eye-level, warm, 4-6s, 24fps. 3) Continuity: seed = base + shot number, "
    "references 0.65-0.8, LoRA 0.7, locked wardrobe, prop, background; last frame N = "
    "first frame N+1. 4) Sound: record voice first, bright alto age 25, 210-230Hz, "
    "150 words/min; dialogue per shot, lip-sync within 80ms, ambience, music under "
    "voice, effects, -14 LUFS. 5) Gate: reject missing notch, scarf, palette, or "
    "face-match below 0.85; deflicker, interpolate, upscale 2x, export 1080x1920. "
    "6) Fix drift: raise reference, cut motion; outfit: relock sheet; sync: retime "
    "phonemes; flicker: lower motion, regenerate. Pip stays Pip."
)


def write_entry(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    write_entry(out_path)
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    try:
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_entry(local_path)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
