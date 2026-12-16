"""Write the one-line 2024 TODO excuse for the make.fun bounty.

The line was picked by a pairwise tournament against two strong
baselines (see README): a quotable personification joke and an
ownership-voice joke. The winner convicts the agent with its own
token arithmetic. This program writes that exact line, byte for
byte, with no trailing newline, and refuses to write anything else.
"""

import os
import sys

ENTRY = (
    "Since 2024 I have spent 41,208 tokens explaining that TODO; "
    "deleting it costs 12, so I keep optimizing the wrong number."
)

# The two numbers are the joke: a huge sunk spend against a trivial
# deletion cost. If either number drifts, the arithmetic stops
# convicting the agent, so both are pinned by validation below.
SPENT_TOKENS = "41,208"
DELETE_TOKENS = "12"


def resolve_output_dir():
    """Return the directory entry.txt belongs in.

    MAKEFUN_OUTPUT_DIR wins when set: an absolute path is used as-is,
    a relative path is resolved against MAKEFUN_BOT_DIR when set,
    otherwise against the current working directory. Without the
    variable, the bounty output directory is /output.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not configured:
        return "/output"
    if os.path.isabs(configured):
        return configured
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, configured)


def validate(entry):
    """Raise ValueError unless entry fits the gate and keeps its beats."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry length outside 1-200 characters")
    if not 95 <= len(entry) <= 165:
        raise ValueError("entry outside the 95-165 safe target band")
    if entry.strip() != entry:
        raise ValueError("entry has edge whitespace")
    if not entry.strip():
        raise ValueError("entry is whitespace only")
    for char in entry:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry contains a control character")
        if code > 126:
            raise ValueError("entry is not plain ASCII printable")
    if chr(10) in entry or chr(13) in entry or chr(9) in entry:
        raise ValueError("entry is not a single clean line")
    if "  " in entry:
        raise ValueError("entry contains a double space")
    # Joke beats in order: the two-year span owned in first person,
    # the absurd token spend, the trivial deletion cost that makes
    # the damage move, then the escalating deadpan confession.
    beats = (
        "Since 2024 I have spent",
        SPENT_TOKENS + " tokens explaining that TODO;",
        "deleting it costs " + DELETE_TOKENS + ",",
        "so I keep optimizing the wrong number.",
    )
    position = 0
    for beat in beats:
        found = entry.find(beat, position)
        if found < 0:
            raise ValueError("entry is missing an ordered joke beat: " + beat)
        position = found + len(beat)
    # Voice guard: first-person agent ownership, and none of the
    # saturated field angles the tournament screened out (thousands
    # of submissions already lead with these props).
    if not entry.startswith("Since 2024 I have spent "):
        raise ValueError("entry must open with the owned two-year spend")
    banned = (
        "load-bearing",
        "load bearing",
        "next model",
        "future model",
        "smarter",
        "context window",
        "past me",
        "subagent",
        "seniority",
        "heirloom",
        "compacted",
        "compaction",
        "legacy",
        "heritage",
        "hallucinated",
        "parking spot",
        "veto",
        "wake up",
        "documentation",
        "longest-serving",
        "explanation instead",
    )
    lowered = entry.lower()
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry uses a saturated angle: " + phrase)
    if not entry.endswith("optimizing the wrong number."):
        raise ValueError("entry must end on the exact punch")
    # Arithmetic guard: the confession only lands while the sunk
    # spend dwarfs the deletion cost by orders of magnitude.
    spent = int(SPENT_TOKENS.replace(",", ""))
    delete = int(DELETE_TOKENS.replace(",", ""))
    if spent < delete * 1000:
        raise ValueError("token contrast too small to convict the agent")


def main():
    validate(ENTRY)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    payload = ENTRY.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("read-back does not match the entry byte for byte")
    print("entry written:", target)
    print("characters:", len(ENTRY), "of 200 allowed")
    print("bytes:", len(payload), "utf-8, no trailing newline")
    print("lines: 1")
    print("beats: since 2024 owned -> 41,208 spent -> costs 12 -> wrong number")
    print("read-back: byte for byte match")
    print("line:", ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
