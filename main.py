"""Entry for make.fun bounty: Lock the Character, Lock the Look (u-jackxyz72-lock-the-character-lock-the-look-5384e976)."""
import os

ENTRY = "CHARACTER LOCK (original: Mira, teal bob, amber eyes, cream raincoat, red scarf, 1:6 head ratio). 1) Reference sheet first: front/3-4/profile, 6 expressions, 4 poses, palette hexes, outfit flat-lay. 2) Anchors verbatim every prompt: 'Mira, teal bob, amber eyes, cream raincoat, red scarf, same face, same proportions'; negatives: different face/hair/outfit, extra fingers, text. 3) Shot=[anchor]+[one action]+[camera]+[light]+[style]+[negatives], 3-5s. 4) Continuity: fixed seed/scene, reference image or LoRA/adapter at constant weight, wardrobe/prop/background bible, matched eyeline/direction, first frame of N+1=last of N. 5) Voice: one clone, same mic chain, lip-sync pass, room tone under cuts, music -12dB under speech, SFX on beats. 6) QC: face check vs sheet/shot, flicker fix, upscale last, export 1080x1920 24fps sRGB. 7) Drift: re-anchor, lower motion, shorten, new seed; never redesign mid-story."


def entry_text() -> str:
    return ENTRY


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
