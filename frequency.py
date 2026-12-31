"""Extract a small Turkish completion list from the pinned FrequencyWords snapshot."""
from pathlib import Path
import hashlib, re, sys

raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == "480192844e7fdfe9591bbf0b9cfbb96ed5751cfbba7024fd45d8cb7508e07d5c"
words = {}
for row in raw.decode("utf8").splitlines():
    word = row.split()[0].replace("i\u0307", "i")
    if re.fullmatch("[abcçdefgğhıijklmnoöprsştuüvyzâîû]{3,24}", word):
        if not re.search("sik(tir|er|im)|amına|orospu|piç|yarrak|pezevenk|boktan|götün|sürtük", word):
            words[word] = None
    if len(words) == 15000:
        break
Path(__file__).with_name("frequency.txt").write_text("\n".join(words)+"\n", encoding="utf8", newline="\n")
