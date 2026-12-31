# Turkish completions

The optional Turkish pack's frequency list is adapted from
[FrequencyWords by Hermit Dave / OpenSubtitles 2018](https://github.com/hermitdave/FrequencyWords/blob/525f9b560de45753a5ea01069454e72e9aa541c6/content/2018/tr/tr_50k.txt)
under [CC BY-SA 4.0](CC-BY-SA-4.0.txt). The list and its derived index retain
that license. Rustype normalizes dotted i, filters characters, length and
some explicit terms, deduplicates, removes counts and keeps 15,000 entries.
Run `python frequency.py path/to/tr_50k.txt` to regenerate it.
The separately authored entries in `words.tsv` and the letter
mapping use the project license, GPL-3.0-only.
