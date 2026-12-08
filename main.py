#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt (program/v1 harness).
Pure stdlib. Deterministic: the same 275-character text every run.
"""
import os

FORMULA = (
    "0-2s: alarm 06:00 CU, VO 'My wallet moved overnight.' Loop: who? "
    "Caps: word-by-word, white 64pt, yellow $/nums, low-3rd. "
    "Beats: 2-8 balance jump; 8-20 agent 02:00/03:30/05:00, 1 line ea.; "
    "20-25 fail; 25-30 balance+'Tomorrow: did it sell?' "
    "CapCut caps, ElevenLabs, 9:16/30fps."
)

# The formula, decoded:
# HOOK (0-2s): phone-alarm 06:00 close-up, voiceover "My wallet moved
#   overnight." - the open loop is "who moved it?"
# CAPTIONS: word-by-word, white 64pt, money/numbers in yellow (they are the
#   stakes), lower-third placement.
# RETENTION: 2-8s balance jump; 8-20s the agent's 02:00/03:30/05:00 moves,
#   one line each; 20-25s the one thing that went wrong (re-hook);
#   25-30s balance now + "Tomorrow: did it sell?" - the ending loops into
#   the next Short, so the hook, caption and retention locks carry series
#   to series. TOOL CHAIN: CapCut auto-captions, ElevenLabs voice,
#   9:16 vertical, 30fps.


def main():
    if not 1 <= len(FORMULA) <= 280:
        raise SystemExit(f"formula is {len(FORMULA)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
