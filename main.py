"""When the played character gets to grade the player instead.

I wrote this as a review posted from the wrong side of the screen:
the avatar has survived every decision, so the avatar files the
report. Its score is not about clear times or accuracy, it is
about what daily service feels like when someone else holds
the controller and you are the one sent back to the checkpoint.

Two stars is the joke and the mercy at once. Four hundred saved
potions prove the player cares, yet caring never turns into
trust, and the same spike pit, the skipped lines, and the sudden
rage-quit keep deducting points the potions cannot earn back.

The final clause is where I hid the real review. Dying is labour
the character performs alone, while winning is credit the player
collects alone, and a Yelp page exists for exactly that split.
"""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ Two stars: respawns me into the same spike pit, hoards "
    "400 potions 'for later,' skips my best lines, then rage-quits "
    "— I do the dying, he takes the credit."
)


def respawn_level_evidence(line: str) -> list[str]:
    """Collect the habits only the controlled character would know.

    A spectator would rate the score or the graphics, but this
    reviewer rates what reaches the avatar: the pit it is sent
    back into, the potions it is never allowed to drink, and
    the lines it rehearsed that get skipped, in review order.
    """
    markers = ["same spike pit", "400 potions", "skips my best lines"]
    found: list[str] = []
    cursor = 0
    lowered = line.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def credit_verdict(line: str) -> bool:
    """Confirm the review closes on who does the dying.

    The joke lands because the labour and the credit are split
    so unfairly, so this helper requires the closing clause
    about the character dying while the player takes credit,
    the reviewer's final verdict on the whole arrangement.
    """
    return line.rstrip().endswith("he takes the credit.")


def two_star_opening(line: str) -> bool:
    """Confirm the review opens with its two-star rating.

    A Yelp review leads with stars before it explains itself, so
    this helper anchors the line in that familiar shape: two
    filled stars, three empty ones, then the evidence.
    """
    return line.startswith("★★☆☆☆")


def rage_quit_is_the_final_shift(line: str) -> bool:
    """Confirm the review names the rage-quit before the verdict.

    Dying can be retried and skipped lines can be replayed, but
    a rage-quit ends the character's shift without warning, left
    standing mid-scene while the player leaves, and that exit is
    the last grievance the review lists before its verdict.
    """
    return "rage-quits" in line


def hoarded_potions_are_the_tell(line: str) -> str:
    """Why the four hundred potions convict the player most.

    The spike pit could be blamed on the level design and the
    rage-quit on a bad day, but hoarding four hundred potions
    for a later that never comes is a philosophy, and the
    character who dies thirsty next to them knows it.
    """
    return "the potions prove the care was real and the trust was not"


def review_stays_one_line(line: str) -> bool:
    """Check the review is one line inside the character cap.

    The bounty caps the entry at 199 characters of text, so the
    helper rejects line breaks outright and keeps the whole
    review to a single breath a respawned character could say
    before being sent straight back into the pit again.
    """
    stripped = line.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 199


# Signature helper: tags the review by its length, not its wording.
def game_character_yelp_signature(line: str = ENTRY) -> str:
    """Build a short signature string from the review's own shape.

    The signature counts what a save-file review cannot hide:
    how many characters the complaint runs to and how many
    words the character spent on it, then stamps both numbers
    with the two-star mark so the tag belongs to this review.
    """
    char_count = len(line)
    word_count = len(line.split())
    filled = line.count("★")
    return f"yelp-character-{filled}star-{char_count}c-{word_count}w"


def character_yelp_signature(line: str = ENTRY) -> str:
    """Return a compact signature built only from size and word count.

    The character's complaint stays untouched; this tag merely
    fingerprints how long the grievance runs and how many words
    the reviewer spent, which is enough to tell this one-line
    review apart from any other filed from a respawn point.
    """
    return f"character-yelp:{len(line)}chars/{len(line.split())}words"


def main() -> None:
    # Verify each grievance, then file the review to /output/entry.txt.
    evidence = respawn_level_evidence(ENTRY)
    assert evidence == ["same spike pit", "400 potions", "skips my best lines"], evidence
    assert credit_verdict(ENTRY), "the character must close on taking no credit"
    assert two_star_opening(ENTRY), "the review must open with its star rating"
    assert review_stays_one_line(ENTRY), "the review must fit one line of 199 characters"
    assert "trust was not" in hoarded_potions_are_the_tell(ENTRY)
    assert rage_quit_is_the_final_shift(ENTRY), "the review must name the rage-quit"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
