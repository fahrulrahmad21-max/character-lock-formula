import os

LINE = """1 LOCK: Ref sheet (front/side/back/3-4+6 faces), original hero. Anchors verbatim per shot: face,hair,eyes,outfit,3-hex palette,4-head build,signature prop.
2 SHOT:'[anchors]+[action]+[setting];cam[locked/push-in 35mm];light[soft key L,warm rim];style[flat 2D clean line];16:9' Neg:'new face/outfit,extra fingers,morph,text,watermark'
3 HOLD: Same seed; REF image-to-video per shot; char-ref/LoRA/adapter 0.7-0.9 if supported. No wardrobe/prop/bg redesign mid-scene. End on still,start next from it; match eyeline/direction.
4 VOICE: One profile (age/accent/pitch/pace),same clone/TTS all lines. 2.5 words/sec; voice first,lip-sync to it,mouth visible close-up. Ambience,music -12dB under speech,SFX on action frame.
5 FINISH: Re-roll drifted part only,stronger ref. Deflicker,edit,2x upscale,interp. 24/30fps; H.264 1080p high-bitrate,-14 LUFS.
6 FIX: Drift:raise ref,shorten shot. Outfit swap:repeat anchor,lower motion. Lip-sync:retime,front angle. Flicker:lower motion/CFG,deflicker."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
