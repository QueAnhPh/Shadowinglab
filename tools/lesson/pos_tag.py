#!/usr/bin/env python3
"""Gắn từ loại (`pos`) cho từ trong flashcard, dựa vào câu ví dụ (spaCy).

  pip install --break-system-packages spacy && python3 -m spacy download en_core_web_sm
  python3 tools/lesson/pos_tag.py data/lessons.json            # gắn cho mọi bộ, chỉ thẻ chưa có pos
  python3 tools/lesson/pos_tag.py data/lessons.json --redo     # gắn lại hết

Giá trị: "danh từ" · "động từ" · "tính từ" · "trạng từ" · "cụm động từ" · "cụm danh từ" · "cụm tính từ" ·
"phrasal verb" · "idiom". Web dùng ở 🧩 Crossword (gợi ý từ loại). make_deck.py gọi tag_item() nếu có spaCy.
"""
import json, re, sys

POS_VI = {"NOUN": "danh từ", "PROPN": "danh từ", "VERB": "động từ", "AUX": "động từ", "ADJ": "tính từ", "ADV": "trạng từ"}
PHRASE_VI = {"NOUN": "cụm danh từ", "PROPN": "cụm danh từ", "VERB": "cụm động từ", "AUX": "cụm động từ", "ADJ": "cụm tính từ", "ADV": "cụm trạng từ"}
PH = re.compile(r"^(sth|sb|sb's|one's|someone|something|somebody|somebody's)$", re.I)
_nlp = None


def nlp():
    global _nlp
    if _nlp is None:
        import spacy
        _nlp = spacy.load("en_core_web_sm", disable=["ner"])
    return _nlp


def core(w):
    w = re.sub(r"\(.*?\)", " ", w)
    return [x for x in re.findall(r"[A-Za-z][A-Za-z'\-]*", w) if not PH.match(x)]


def match_tokens(doc, words):
    """vị trí cụm trong câu ví dụ (cho phép đuôi -s/-ed/-ing, chia động từ theo lemma)."""
    ws = [x.lower() for x in words]
    toks = [t for t in doc if not t.is_punct]
    for i in range(len(toks)):
        j, k, got = i, 0, []
        while j < len(toks) and k < len(ws):
            t = toks[j]
            tl, ll = t.text.lower(), t.lemma_.lower()
            w = ws[k]
            if tl == w or ll == w or (len(w) >= 4 and tl.startswith(w[:-1])):
                got.append(t); j += 1; k += 1
            elif k > 0 and len(got) and j - i < len(ws) + 2 and w not in ("a", "the"):
                j += 1  # cho chen 1 tu (vd. "beat the morning traffic")
            else:
                break
        if k == len(ws):
            return got
    return None


def head_pos(tokens):
    for t in tokens:
        if t.pos_ in ("VERB", "AUX") and t.lemma_ not in ("be",):
            return "VERB"
    if tokens[0].lemma_ == "be" and len(tokens) > 1:
        return next((t.pos_ for t in tokens[1:] if t.pos_ in ("ADJ", "VERB", "NOUN")), "VERB")
    root = [t for t in tokens if t.head not in tokens or t.head == t]
    return (root[0] if root else tokens[-1]).pos_


def tag_item(it):
    typ = it.get("type", "")
    if typ == "Phrasal verb":
        return "phrasal verb"
    if typ == "Idiom":
        return "idiom"
    words = core(it.get("w", ""))
    if not words:
        return ""
    doc = nlp()(it.get("ex", "") or " ".join(words))
    toks = match_tokens(doc, words) or [t for t in nlp()(" ".join(words)) if not t.is_punct]
    if not toks:
        return ""
    if len(words) == 1 and typ == "Vocab":
        return POS_VI.get(toks[0].pos_, "")
    p = PHRASE_VI.get(head_pos(toks), "")
    if not p and words[0].lower() in ("a", "an", "the"):
        p = "cụm danh từ"
    return p


def main():
    path = sys.argv[1]
    redo = "--redo" in sys.argv
    d = json.load(open(path, encoding="utf-8"))
    n = 0
    for D in d.get("decks", []):
        for c in D.get("cards", []):
            for it in c.get("items", []):
                if redo or not it.get("pos"):
                    p = tag_item(it)
                    if p:
                        it["pos"] = p
                        n += 1
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"gắn pos cho {n} từ")


if __name__ == "__main__":
    main()
