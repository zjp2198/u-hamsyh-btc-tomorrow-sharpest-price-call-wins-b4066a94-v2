#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

A small program that writes tomorrow's BTC call — one committed direction,
one named catalyst, one exact invalidation level — to /output/entry.txt.

The call is built from the tape as of the morning of 2026-12-08 (UTC):
BTC bounced ~19% off Saturday's $40,875 low (its weakest since January 2024)
after Anthropic and OpenAI said the encryption flaws their unreleased models
found pose no immediate threat, defusing the post-quantum panic that drove
$4.5B of liquidations. BTC now trades near $47,500, still below every weekly
moving average, with the daily RSI under 14 — deeply oversold. The next
24 hours hold the Fed's rate decision, where a 25bp hike is fully priced in
(CME FedWatch: unanimous odds), so the hike itself is no fresh selling
pressure. Thesis: the oversold bounce extends through the decision.

No network access is used: the call is fixed at build time from the levels
above, so the program is fully deterministic — the same input always
produces the same text.
"""

import os
import re

# --- The call, as its components -------------------------------------------
# Direction and price path: one committed view, no hedge.
DIRECTION = "long"
TARGET_USD = 50_000          # round number lost on Friday; the bullish trigger
REFERENCE_LOW_USD = 40_875   # Saturday's low, weakest since January 2024
INVALIDATION_USD = 45_000    # a daily close below this breaks the bounce

# Catalyst: the named event inside the next 24 hours and its mechanism.
CATALYST = (
    "the Fed's rate decision, the fully priced 25bp hike clearing "
    "the last overhang"
)

# The two-sentence call. Sentence 1: direction, target, catalyst.
# Sentence 2: exact invalidation — a concrete price and a checkable condition.
CALL = (
    "Bitcoin pushes through $50,000 tomorrow as the oversold bounce off "
    "Saturday's $40,875 low runs into the Fed's rate decision, the "
    "fully priced 25bp hike clearing the last overhang. "
    "The call is dead on a daily close below $45,000, which breaks the "
    "bounce structure and reopens the $40,875 low."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def build_call() -> str:
    """Assemble the call and check it against the competition gate."""
    text = CALL.strip()
    if not text or text.isspace():
        raise ValueError("call is empty")
    if not 1 <= len(text) <= 400:
        raise ValueError(f"call is {len(text)} chars, gate allows 1-400")
    sentences = [s for s in re.split(r"[.!?]\s+", text) if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"call has {len(sentences)} sentences, gate allows 1-2")
    return text


def main() -> None:
    text = build_call()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
