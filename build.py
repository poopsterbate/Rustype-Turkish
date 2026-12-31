"""Build the portable, data-only Rustype Turkish language pack."""
from pathlib import Path
root = Path(__file__).resolve().parent


def rows(name):
    return (root / name).read_text(encoding="utf-8").splitlines()


output = ["Rustype language 1\ttr\tTürkçe"]
fold = {}
for line in rows("letters.tsv"):
    pair, key = line.split("\t")
    output.append("L\t" + line)
    for letter in pair:
        fold[letter] = key
for line in rows("ui.tsv"):
    output.append("U\t" + line)


def normalize(word):
    key = "".join(fold.get(c, c.lower()) for c in word)
    assert key.isascii() and key.isalpha() and 2 <= len(key) <= 32, word
    return key


words = {}
for line in rows("words.tsv"):
    word, hanzi, reading = line.split("\t")
    output.append(f"G\t{normalize(word)}\t{line}")
    words.setdefault(word.lower(), word)
for word in rows("frequency.txt"):
    words.setdefault(word.lower(), word)
for word in sorted(words.values(), key=lambda w: normalize(w)[:2]):
    output.append(f"W\t{normalize(word)}\t{word}")
(root / "Rustype.rtlang").write_text("\n".join(output) + "\n", encoding="utf-8", newline="\n")
print(f"{len(words)} words, {len(rows('words.tsv'))} definitions, {len(rows('ui.tsv'))} translations")
