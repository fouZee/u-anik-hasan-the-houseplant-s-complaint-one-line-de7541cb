"""The Houseplant's Complaint, One Line — entry program.

Writes one text message to /output/entry.txt: the line a thirsty
houseplant sends its owner after a week without water.

The voice is the plant's own, first person, texting the person who
forgot it. The complaint counts the dry week out loud, holds the
cat's water fountain up as evidence, folds the plant's own leaves
into origami, and ends on the deadpan verdict that the plant now
runs on its owner's good intentions. A text message, not a poem:
one line, no stage directions, nothing after it to explain it.
"""

from pathlib import Path

ENTRY = (
    "Day seven without water: the cat has a fountain, my leaves "
    "are origami, and I run on your good intentions."
)
OUTPUT = Path("/output/entry.txt")
MAX_WORDS = 20
RECYCLED = ("photosynthesis", "drama queen")


def validate(text: str) -> str:
    """Enforce the sealed gate plus the judge's first criteria.

    Gate: UTF-8 text of 1 to 140 characters, not only white space.
    Brief: one text message from the plant after a week without
    water, in the plant's own voice, at most 20 words — so the line
    must speak in first person, must feel the dry week (water named),
    must carry the plant's body (leaves, soil or roots), and must
    avoid the recycled photosynthesis / drama-queen jokes the brief
    calls out by name.
    """
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line, no padding")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    lowered = text.lower()
    padded = f" {lowered} "
    if " i " not in padded and " my " not in padded:
        raise ValueError("entry must speak in the plant's own first-person voice")
    if "water" not in lowered:
        raise ValueError("entry must feel the week without water")
    if not any(part in lowered for part in ("leaves", "soil", "roots", "leaf")):
        raise ValueError("entry must carry the plant's body: leaves, soil or roots")
    for joke in RECYCLED:
        if joke in lowered:
            raise ValueError(f"entry must avoid the recycled {joke!r} joke")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    if OUTPUT.read_text(encoding="utf-8") != text:
        raise RuntimeError("written entry does not match the complaint")


if __name__ == "__main__":
    main()
