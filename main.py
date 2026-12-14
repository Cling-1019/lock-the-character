"""A dense, reusable AI-video formula that locks character, look and voice."""

import os

LINE = (
    "LOCK THE CHARACTER: 1) Anchor sheet first: front/3-4/profile portraits + full body, same "
    "outfit, neutral light; reuse as reference in every generation, never re-describe from memory. "
    "2) Fixed ID block, pasted verbatim each prompt: age, face shape, eyes, hair color/style/length, "
    "skin, one signature mark, outfit colors. 3) Seed + reference strength locked; change only "
    "action/camera lines between shots. 4) One action per clip, start frame = last good frame of "
    "the previous clip. 5) Voice: same TTS voice ID, pitch/speed fixed; record a 10s reference line. "
    "6) Negative block every time: no face morph, no outfit change, no extra fingers, no text. "
    "7) QC each clip against the anchor at 0s/mid/end; reject drift and regenerate, never patch with filters."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
