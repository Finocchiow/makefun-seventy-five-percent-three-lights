#!/usr/bin/env python3
"""The Product Photo Prompt Formula: a reusable e-commerce photo prompt.

The formula is one locked template plus one filled example. The template
fixes the slots a seller must decide (product, angle, lens, background,
surface, light, style) and the quality guards that keep a generated photo
usable (75% of a square frame, label facing camera, true color, controlled
reflections, neutral white balance, one scale prop, no hands or added
text). The example proves the template by instantiating every slot for an
amber serum dropper, coin included as the scale prop.
"""
import os
from pathlib import Path

TEMPLATE = (
    "TEMPLATE: E-commerce photo of [PRODUCT: name, material, color, hero "
    "detail], [ANGLE: 45-degree / eye-level / top-down], [LENS: 85mm, f/8], "
    "centered on [BACKGROUND: seamless color], [SURFACE: matte plinth], "
    "[LIGHT: softbox upper-left 45 degrees + fill card right + rim light "
    "behind], soft contact shadow, [STYLE: clean premium / bright playful "
    "/ moody luxury], fills 75% of square frame, label facing camera, "
    "sharp, true color, controlled reflections, neutral white balance, "
    "one scale prop, no hands/text/watermark."
)
EXAMPLE = (
    "EXAMPLE: Amber glass 30ml serum dropper, gold collar, 45-degree, "
    "85mm f/8, warm-white seamless, pale stone plinth, softbox upper-left, "
    "fill card right, rim light, clean premium, fills 75%, label facing "
    "camera, true color, one coin beside base, no hands/text."
)
TEXT = TEMPLATE + "\n" + EXAMPLE
GATE = 780
WORD_GATE = 120


def validate(text: str) -> None:
    """Hold the formula to the bounty gate: 1-780 chars, under 120 words."""
    if not 1 <= len(text) <= GATE:
        raise ValueError(f"text is {len(text)} characters, gate is {GATE}")
    if len(text.split()) > WORD_GATE:
        raise ValueError(f"text is {len(text.split())} words, gate is {WORD_GATE}")
    for slot in ("[PRODUCT", "[ANGLE", "[LENS", "[BACKGROUND", "[SURFACE",
                 "[LIGHT", "[STYLE"):
        if slot not in text:
            raise ValueError(f"template is missing the {slot} slot")
    # The example must prove the template: same frame fill, same light trio.
    for proof in ("fills 75%", "softbox upper-left", "fill card right",
                  "rim light", "label facing camera"):
        if text.count(proof) < 2:
            raise ValueError(f"example does not instantiate {proof!r}")


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(TEXT)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"{len(TEXT)}/{GATE} characters, {len(TEXT.split())}/{WORD_GATE} words")


if __name__ == "__main__":
    main()
