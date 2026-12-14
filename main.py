"""The Product Photo Prompt Formula.

Writes one reusable AI image-prompt formula (template + filled example,
under 120 words) to /output/entry.txt.
ENTRY_OUT / MAKEFUN_OUTPUT_DIR override the path for local testing
only; the judged run uses the default.
"""
import os

ENTRY = (
    'FORMULA: "[PRODUCT+size+material+color], single product only, '
    "centered, 70% frame fill, three-quarter view, 30° above, label facing "
    "camera, exact label text '[TEXT]', seamless [BACKGROUND hex], 5500K "
    "key softbox 45° left, fill right 1:3, 85mm, f/8, tack-sharp, "
    'color-accurate, soft contact shadow, no hands/props/extra '
    'text/warping."\n'
    'EXAMPLE: "Matte-black 250ml shampoo bottle, single product only, '
    "centered, 70% frame fill, three-quarter view, 30° above, label facing "
    "camera, exact label text 'PURE', seamless #FFFFFF, 5500K key softbox "
    "45° left, fill right 1:3, 85mm, f/8, tack-sharp, color-accurate, soft "
    'contact shadow, no hands/props/extra text/warping."\n'
    'Lock ratios, not adjectives: "professional" drifts; 70%+1:3 repeats '
    "catalog-wide. Glass/metal: reflect one large white card, black edge "
    "card for outline. White-on-white: use #E8E8E8, not #FFFFFF."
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
    # Structure: formula line, filled example line, failure-mode line.
    lines = ENTRY.splitlines()
    assert len(lines) == 3, f"entry has {len(lines)} lines, expected 3"
    assert lines[0].startswith("FORMULA:"), "line 1 must be the formula"
    assert lines[1].startswith("EXAMPLE:"), "line 2 must be the example"
    # The template keeps its slots; the example must fill every one.
    for slot in ("[PRODUCT", "[TEXT]", "[BACKGROUND"):
        assert slot in lines[0], f"formula is missing slot {slot}"
    assert "[" not in lines[1], "example still contains an unfilled slot"
    # Locked ratios must match between formula and example, so a future
    # edit to one line cannot silently desync the catalog settings.
    for token in ("70%", "30°", "5500K", "45°", "1:3", "85mm", "f/8"):
        assert token in lines[0] and token in lines[1], (
            f"locked setting {token} must appear in formula and example"
        )
    out = output_path()
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
