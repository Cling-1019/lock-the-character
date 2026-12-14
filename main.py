"""Lock the character, lock the look (<=1000 chars)."""
import os

LINE = (
    "1) Reference sheet first: front/side/back, face, hair, outfit, palette, proportions; name 5 identity anchors. "
    "2) Every shot prompt: [anchor block verbatim] + action + camera + lighting + style + negative: no new outfit, no face drift. "
    "3) Continuity: same seed, same reference image, LoRA/adapter if available, wardrobe and props locked, match-on-action cuts. "
    "4) Voice: one voice profile, fixed pitch/pace, dialogue timed to lip-sync, ambience/music/SFX stems separate. "
    "5) QC: upscale, interpolate, check face/hands/props every shot, export 1080p. "
    "Fix drift by re-anchoring to the sheet, never by redesigning mid-story."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
