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

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
