"""Write one reusable AI-video formula that locks an animated character's look.

The formula is assembled from six named steps so each rule can be checked
against the brief: reference sheet, shot template, continuity, voice,
finish/QC, and troubleshooting. The gate allows at most 1000 characters.
"""

import os

LOCK = (
    "1 LOCK: Ref sheet (front/side/back/3-4+6 faces), original hero. "
    "Anchors verbatim per shot: face,hair,eyes,outfit,3-hex palette,"
    "4-head build,signature prop."
)
SHOT = (
    "2 SHOT:'[anchors]+[action]+[setting];cam[locked/push-in 35mm];"
    "light[soft key L,warm rim];style[flat 2D clean line];16:9' "
    "Neg:'new face/outfit,extra fingers,morph,text,watermark'"
)
HOLD = (
    "3 HOLD: Same seed; REF image-to-video per shot; "
    "char-ref/LoRA/adapter 0.7-0.9 if supported. "
    "No wardrobe/prop/bg redesign mid-scene. "
    "End on still,start next from it; match eyeline/direction."
)
VOICE = (
    "4 VOICE: One profile (age/accent/pitch/pace),same clone/TTS all lines. "
    "2.5 words/sec; voice first,lip-sync to it,mouth visible close-up. "
    "Ambience,music -12dB under speech,SFX on action frame."
)
FINISH = (
    "5 FINISH: Re-roll drifted part only,stronger ref. "
    "Deflicker,edit,2x upscale,interp. 24/30fps; "
    "H.264 1080p high-bitrate,-14 LUFS."
)
FIX = (
    "6 FIX: Drift:raise ref,shorten shot. "
    "Outfit swap:repeat anchor,lower motion. "
    "Lip-sync:retime,front angle. Flicker:lower motion/CFG,deflicker."
)

STEPS = [LOCK, SHOT, HOLD, VOICE, FINISH, FIX]
ENTRY = "\n".join(STEPS)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
