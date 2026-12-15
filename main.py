#!/usr/bin/env python3
"""Lock the Character, Lock the Look — make.fun entry.

Writes one reusable AI-video formula (at most 1000 characters) to
/output/entry.txt. The formula locks an original hero, Pip, across
shots: reference sheet, verbatim identity anchors, a shot template,
continuity rules, one voice with lip-sync, QC/export defaults, and a
troubleshooting checklist — dense enough to run end to end.
"""

import os

ENTRY = """LOCK THE LOOK (Pip, 8; 4-head proportions)
1 REF SHEET: front/side/back, 6 expressions, 4 poses on white = PIP_REF.png. Anchors verbatim each prompt: 'Pip, round face, teal bob, amber eyes, mustard hoodie, red sneakers, flat 2D storybook, thick outlines, teal/mustard/red'.
2 SHOT: [anchors]+[action]+[camera wide/medium/close-up, angle]+[lighting]+[background]. Negative: 'extra fingers, outfit/hairstyle change, photorealistic, text'.
3 CONTINUITY: fixed seed/scene; image-to-video from PIP_REF or prior last frame; LoRA/adapter 0.7 if supported; wardrobe/props/backgrounds locked; match-cut on movement, else 6-frame dissolve.
4 SOUND: one voice (bright child, +2 pitch, 150wpm), <=8 words/line; voice first, lip-sync to audio; ambience -30dB, music -18dB under dialogue, SFX on beats.
5 QC: upscale 2x, interpolate 24fps, deflicker, inpaint hands/eyes; export 1080x1920 H.264, -14 LUFS.
FIX: drift->ref up, motion down; outfit swap->restate anchors; sync off->shorten line; flicker->lock seed."""

MAX_CHARS = 1000


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-1000 chars, not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must be trimmed")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
