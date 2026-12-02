#!/usr/bin/env python3
"""Gắn hình cho thẻ flashcard: lấy đúng hình thẻ từ trong PPT giáo án (cùng hình HS thấy trên lớp).

  python3 tools/lesson/fc_pics.py data/lessons.json --pptx "Session 4_Speaking.pptx" "Session 5_Speaking.pptx" [--decks dt4,dt5]

- Trong PPT: thẻ từ = ô chữ có dòng đầu "<từ> <band>" (vd. "commute 5.5–6.5") + hình gần nhất trên cùng slide.
- Thẻ flashcard: lấy hình của từ đầu tiên trong nhóm có hình (items[0] trước); không có thì để trống.
- Hình lưu media/fc/<sha1 10 ký tự>.png (160 px), thẻ thêm "pic": "media/fc/….png". Không ghi đè pic đã có (trừ --redo).
"""
import argparse, hashlib, io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def norm(w):
    w = re.sub(r"\(.*?\)", " ", w.lower())
    w = re.sub(r"\b(sth|sb|sb's|one's|someone|something)\b", " ", w)
    return re.sub(r"[^a-z' ]+", " ", w).split()


def ppt_map(files):
    from pptx import Presentation
    m = {}
    for f in files:
        for s in Presentation(f).slides:
            pics = [sh for sh in s.shapes if sh.shape_type == 13]
            if not pics:
                continue
            for t in s.shapes:
                if not (t.has_text_frame and t.text_frame.text.strip()):
                    continue
                head = t.text_frame.text.split("\n")[0].strip()
                mm = re.match(r"^(.+?)\s+\d", head)
                if not mm:
                    continue
                key = " ".join(norm(mm.group(1)))
                if key and key not in m:
                    pc = min(pics, key=lambda q: abs(q.top - t.top) + abs(q.left - t.left))
                    if abs(pc.top - t.top) + abs(pc.left - t.left) < 9525 * 220:
                        m[key] = pc.image.blob
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lessons")
    ap.add_argument("--pptx", nargs="+", required=True)
    ap.add_argument("--decks", default="")
    ap.add_argument("--redo", action="store_true")
    a = ap.parse_args()
    from PIL import Image
    m = ppt_map(a.pptx)
    print(f"{len(m)} thẻ từ có hình trong PPT")
    d = json.load(open(a.lessons, encoding="utf-8"))
    want = set(filter(None, a.decks.split(",")))
    out = os.path.join(ROOT, "media", "fc")
    os.makedirs(out, exist_ok=True)
    stat = {}
    for D in d.get("decks", []):
        if want and D["id"] not in want:
            continue
        n = 0
        for c in D["cards"]:
            if c.get("pic") and not a.redo:
                continue
            blob = next((m[" ".join(norm(it["w"]))] for it in c["items"] if " ".join(norm(it["w"])) in m), None)
            if not blob:
                continue
            im = Image.open(io.BytesIO(blob)).convert("RGBA").resize((160, 160), Image.LANCZOS)
            bio = io.BytesIO(); im.save(bio, "PNG", optimize=True)
            name = hashlib.sha1(bio.getvalue()).hexdigest()[:10] + ".png"
            open(os.path.join(out, name), "wb").write(bio.getvalue())
            c["pic"] = "media/fc/" + name
            n += 1
        stat[D["id"]] = f"{n + sum(1 for c in D['cards'] if c.get('pic')) - n}/{len(D['cards'])}"
    json.dump(d, open(a.lessons, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("thẻ có hình:", stat)


if __name__ == "__main__":
    main()
