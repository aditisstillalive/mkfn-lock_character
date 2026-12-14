"""make.fun entry: Lock the Character, Lock the Look.

Writes one reusable AI-video formula to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1 to 1000 characters (newlines count), not blank.
The judge sees only this text, paired A/B against another formula.

Judge criteria, most important first (checklist):
 [1] on subject: one reusable formula keeping character, voice and finish
 [2] character lock: ref sheet, anchors (face/hair/outfit/colours/proportions),
     continuity (seed, ref image, LoRA/adapter, wardrobe, props, BG, transitions)
 [3] sound: voice profile, dialogue timing, lip-sync, ambience/music/SFX on action
 [4] picture: upscale, interpolation, artifact/flicker/drift fixes, export settings
 [5] reuse: shot template (char/action/camera/light/style/negative), checklist

Angles considered (pass 1): a checklist-only card; a prose recipe; a
tool-specific recipe; a per-scene table; a "bible + template + QC" card with
one filled example. Picked the last: named slots and exact values in every
section, so a first-time creator copies it and fills in nothing but the action.
Original character: PIP, a courier fox.
"""
import os

# Pass 2 (brief re-read, criteria 3 and 5): the checklist was one line and
# lip-sync was just "pass". Freed space (title, repeated style in the example,
# wordy continuity) now buys fault->fix pairs and a concrete lip-sync step.
# Pass 3 (agy review): header names an open pipeline (LoRA/IP-Adapter weights
# need one); generic [CHAR+3 anchors] slot; continuous shots chain frames but
# cuts restart from the ref (lip-sync close-ups are cuts); generic QC line;
# dialogue-referenced loudness (VO -16 / music -22 / ambience -30 LUFS).
SECTIONS = [
    "CHAR LOCK FORMULA (ex: PIP, i2v/Comfy)",
    "1 REF SHEET, grey bg: front/3-4/side/back + happy/angry/sad. "
    "Anchors: fox, 4 heads tall, amber eyes, white blaze, notched left ear; "
    "teal cap, red scarf, mustard bag; #E07A2F #1F8A8A #C8102E.",
    "2 LOCK: all shots: ref + LoRA 0.8/IP-Adapter 0.7, "
    "seed 4417, fixed props/wardrobe; 1 BG plate/location; "
    "continuous: last->first frame; cut: from ref.",
    "3 SHOT: [CHAR+3 anchors] [action] [camera/lens] [light] "
    "[flat 2D cel] | NEG: new outfit, extra limbs, hue shift, text, flicker. "
    "Ex: PIP, notched ear, red scarf, teal cap, leaps a puddle, low side 35mm, dusk rim light.",
    "4 SOUND: one TTS voice ID, speed 1.0, warm alto; record VO first, cut to it; "
    "lip-sync close-ups to VO; VO -16 LUFS, music -22 ducked, ambience -30, SFX on contact frames.",
    "5 FINISH: 2x upscale, RIFE to 24fps, deflicker, face fix 0.3; H.264 1080p 24fps 12Mbps, AAC 48k.",
    "6 QC/shot: anchors, head ratio, voice match? Drift: LoRA 0.9+re-seed; "
    "flicker: cut motion; lips off: re-sync; outfit swap: NEG it.",
]
TEXT = "\n".join(SECTIONS)
LIMIT = 1000


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars")


if __name__ == "__main__":
    main()
