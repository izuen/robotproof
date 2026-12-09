import os

# One sentence, 25 words: a proof of humanity built from small,
# concrete, gloriously incompetent human failures no agent can claim.
ENTRY = "I failed this CAPTCHA three times, cried at a microwave manual, and still can't fold a fitted sheet, so no robot is this gloriously incompetent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
