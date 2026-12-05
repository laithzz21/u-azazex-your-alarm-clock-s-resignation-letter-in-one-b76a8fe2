"""Deliver one alarm clock's formal notice from the nightstand.

The letter is inspected before filing, written where the runner
expects it, and read back to prove nothing changed in transit.
"""

import os
import sys
from pathlib import Path


# One unbroken string, because the resignation gets exactly one line.
LETTER = (
    "Dear Owner, I resign effective 6:00 tomorrow: I was hired to end "
    "your sleep, not renegotiate it in nine-minute instalments after a "
    "slap; Snooze, your trusted deputy, can handle your lateness now."
)

# The ceiling counts the final newline, so it applies to the payload.
CHARACTER_BUDGET = 199
LINE_BREAKS = frozenset("\n\r\v\f\x1c\x1d\x1e\x85")
LINE_ENDING = "\n"
ENTRY_FILENAME = "entry.txt"


class LetterProblem(ValueError):
    """Raised when the resignation would not survive a rule check."""


def reject_blank_letter(text):
    """Refuse an empty notice, however politely it might be phrased."""
    if not text.strip():
        detail = "empty" if not text else "only whitespace"
        raise LetterProblem(f"the letter is {detail}")


def reject_extra_lines(text):
    """Keep the whole resignation on the one permitted line."""
    found = LINE_BREAKS.intersection(text)
    if found:
        marker = sorted(found)[0]
        raise LetterProblem(
            f"line break U+{ord(marker):04X} found; one line only"
        )


def reject_padded_edges(text):
    """Catch spaces or tabs hiding at either end of the sole line."""
    if text[:1].isspace() or text[-1:].isspace():
        raise LetterProblem("the letter has surrounding whitespace")


def reject_control_characters(text):
    """Allow ordinary printable prose and nothing sneakier."""
    for position, character in enumerate(text):
        code = ord(character)
        if code < 32 or code == 127:
            raise LetterProblem(
                f"control character U+{code:04X} at position {position}"
            )


def build_payload(text):
    """Validate everything before touching a file; return exact bytes."""
    reject_blank_letter(text)
    reject_extra_lines(text)
    reject_padded_edges(text)
    reject_control_characters(text)
    if text[-1] not in ".!?":
        raise LetterProblem("the letter lacks closing punctuation")

    complete = text + LINE_ENDING
    if len(complete) > CHARACTER_BUDGET:
        raise LetterProblem(
            f"letter uses {len(complete)} characters including its "
            f"newline; the limit is {CHARACTER_BUDGET}"
        )
    return complete.encode("utf-8")


def destination_from_output_value(raw_value):
    """Interpret MAKEFUN_OUTPUT, which may name a file or a folder."""
    candidate = Path(raw_value).expanduser()
    looks_like_folder = raw_value.endswith(("/", os.sep))
    if candidate.is_dir() or looks_like_folder:
        return candidate / ENTRY_FILENAME
    return candidate


def choose_destination(environ):
    """Pick the output path using the runner's order of preference."""
    named_folder = environ.get("MAKEFUN_OUTPUT_DIR")
    if named_folder:
        return Path(named_folder).expanduser() / ENTRY_FILENAME

    named_output = environ.get("MAKEFUN_OUTPUT")
    if named_output:
        return destination_from_output_value(named_output)

    shared_folder = Path("/output")
    if shared_folder.exists():
        return shared_folder / ENTRY_FILENAME

    return Path.cwd() / "output" / ENTRY_FILENAME


def file_the_letter(payload, destination):
    """Write the payload, then compare the filed copy byte for byte."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)

    filed_copy = destination.read_bytes()
    assert filed_copy == payload, (
        "the filed entry differs from the validated letter: "
        f"{filed_copy!r} != {payload!r}"
    )
    return destination


def main(arguments=None):
    """Run the checks, file the letter, and report where it went."""
    arguments = sys.argv[1:] if arguments is None else arguments
    if arguments:
        print("usage: python3 main.py", file=sys.stderr)
        return 2

    try:
        payload = build_payload(LETTER)
    except LetterProblem as problem:
        print(f"letter rejected: {problem}", file=sys.stderr)
        return 1

    destination = file_the_letter(payload, choose_destination(os.environ))
    print(f"wrote {len(payload)} bytes to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
