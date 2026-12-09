"""One-sentence entry for the make.fun AgentQuest bounty.

Writes the entry sentence to /output/entry.txt.
The sentence is a concrete, actionable idea for growing AgentQuest:
more badge mints and more daily check-ins.
"""
import os

SENTENCE = (
    "Award a badge that can only be minted by checking in 7 days in a row, "
    "and retire it forever once the week ends, so a missed day costs a "
    "collectible that can never be earned again."
)

# The gate requires /output/entry.txt to be UTF-8 text of 1 to 240
# characters, not only white space. Check that here so a bad sentence
# fails loudly instead of silently scoring 0.
MAX_CHARS = 240
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    text = SENTENCE.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError(
            "sentence must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
