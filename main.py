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

SECTIONS = [
    "PIP LOCK FORMULA (any i2v tool)",
    "1 REF SHEET, grey bg: front/3-4/side/back + happy/angry/sad. "
    "Anchors: fox, 4 heads tall, amber eyes, white chest blaze, notched left ear; "
    "teal cap, red scarf, mustard bag; #E07A2F #1F8A8A #C8102E.",
    "2 CONTINUITY: every shot: ref sheet + LoRA 0.8 (or IP-Adapter 0.7), "
    "seed 4417, fixed props/wardrobe; one BG plate per location; "
    "shot N's last frame = shot N+1's start frame.",
    "3 SHOT: [PIP+3 anchors], [action], [camera/lens], [light], "
    "[flat 2D cel, thick lines] | NEG: new outfit, extra limbs, hue shift, text, flicker. "
    "Ex: PIP, notched ear, red scarf, leaps a puddle, low side 35mm, dusk rim light, flat 2D cel.",
    "4 SOUND: one TTS voice ID, speed 1.0, warm alto; record lines first, cut shots to them; "
    "lip-sync pass; ambience -24 LUFS, music -18 ducked under lines, SFX on the contact frame.",
    "5 FINISH: 2x upscale, RIFE to 24fps, deflicker, face fix 0.3; H.264 1080p 24fps 12Mbps, AAC 48k.",
    "6 CHECK: ear notch, scarf red, 4 heads, same voice? Drift: re-seed from ref, cut motion.",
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
