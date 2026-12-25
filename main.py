"""One-line world prediction for 2030, 180 characters — make.fun entry.

Eerie plausibility through evidence, not gadgetry: the fridge does not
talk, it files a photo with a timestamp. You are the victim, your mum
is the second voice, and the verdict lands in the last two words.
No pet detail: in an everyday-life prediction brief a dog would steal
the subject the way it did in the late-to-work excuse.
"""
import os


def get_line():
    opening = (
        "2030: your fridge sends the family group a 7:03 a.m. photo "
        "of the empty dumpling plate, names you the last person awake,"
    )
    # Revision: mum's reply stays two words — a verdict, not a
    # conversation. Anything after "case closed" would explain it.
    verdict = "case closed."
    ending = f"and your mum replies: {verdict}"
    return f"{opening} {ending}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
