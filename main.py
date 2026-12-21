"""AI Stocks or Bitcoin: One Line, One Year Out.

First draft: "Over the next 12 months, AI stocks beat Bitcoin:
Bitcoin is a claim on scarce money; AI is a claim on the world's
payroll, and payroll renews every quarter."

Second editing pass, in the order the judge reads it: the call
first (AI stocks over Bitcoin, next 12 months, no hedge), then the
parallel claims that carry the why — scarce money against the
world's payroll — and the recurring-quarter close that turns the
image into an earnings mechanism. The pass cut the buried time
clause and the repeated "is a claim on" so both claims land with
the same verb. One line, 140 of at most 180 characters, written
to /output/entry.txt.
"""

import os

CALL = "AI stocks beat Bitcoin over the next 12 months:"
# The comparison: a fixed pool of scarce money against the largest
# recurring cost pool in the economy.
BITCOIN_CLAIM = "Bitcoin claims scarce money,"
AI_CLAIM = "AI claims the world's payroll"
# Why it compounds: payroll is spent again every quarter.
CLOSE = "and payroll renews every quarter."
CHARACTER_CAP = 180


def entry():
    return f"{CALL} {BITCOIN_CLAIM} {AI_CLAIM}—{CLOSE}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
