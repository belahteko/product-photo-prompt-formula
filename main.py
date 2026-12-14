"""The Product Photo Prompt Formula.

Writes one reusable AI image-prompt formula (template + filled example,
under 120 words) to /output/entry.txt.
ENTRY_OUT / MAKEFUN_OUTPUT_DIR override the path for local testing
only; the judged run uses the default.
"""
import os

ENTRY = (
    'FORMULA: "[PRODUCT + size + material + color], centered, filling 70% '
    "of frame, three-quarter view, 30° above, seamless [BACKGROUND hex], "
    "key softbox 45° left, 5500K, fill right at 1:3 ratio, 85mm lens, f/8, "
    "clean catalog style, tack-sharp label, soft contact shadow, no hands, "
    'props, or extra text."\n'
    'EXAMPLE: "Matte-black 250ml shampoo bottle, centered, filling 70% of '
    "frame, three-quarter view, 30° above, seamless #FFFFFF, key softbox "
    "45° left, 5500K, fill right at 1:3, 85mm, f/8, clean catalog style, "
    "tack-sharp label, soft contact shadow, no hands, props, or extra "
    'text."\n'
    'Lock ratios, not adjectives: "professional" drifts; 70% + 1:3 repeats '
    "across a catalog. Glass/metal failure: reflect one large white card; "
    "add black edge card for outline."
)


def output_path() -> str:
    if os.environ.get("ENTRY_OUT"):
        return os.environ["ENTRY_OUT"]
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    # Gate self-check: fail loudly rather than submit an invalid entry.
    words = len(ENTRY.split())
    assert ENTRY.strip(), "entry must not be only white space"
    assert words < 120, f"entry is {words} words, gate is under 120"
    out = output_path()
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
