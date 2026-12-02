#!/usr/bin/env python3
"""Ô chữ ôn 8 từ cũ đầu buổi (thay slide "Quiz nhớ lại").

  python3 tools/lesson/crossword.py tools/lesson/crossword/<id>.txt \
      --pptx "Session 4_Speaking.pptx" "Session 5_Speaking.pptx" --shot crossword.png

File từ (mẫu tools/lesson/crossword/dt7.txt):
  #id=dt7
  #sub=Session 7 · words from Session 4–5
  commute|Vocab|5.5–6.5|noun|the trip you make every day between home and work|đi lại hằng ngày|My commute takes forty minutes.|
  (cột: cụm hiển thị | Vocab / Phrasal verb / Idiom | band | từ loại (noun · verb · adj. · adv. · n. phr. · v. phr. · phr. v. · idm.) |
   gợi ý tiếng Anh (không chứa đáp án) | nghĩa Việt | câu ví dụ ngắn ≤ 12 từ có chứa đúng từ (web tự che) | ảnh .png (trống = lấy từ --pptx))

Ra: <id>.html = 1 file HTML độc lập (template.html + dữ liệu, ảnh nhúng sẵn) → publish đè lên artifact Crossword cố định của lớp;
    --shot = ảnh 1280×720 cho slide 3. Không dùng SpeakBack.
"""
import argparse, base64, io, json, os, random, re, sys



IRR = {"be": "be|is|am|are|was|were|been|being", "have": "have|has|had|having", "go": "go|goes|went|gone|going",
       "get": "get|gets|got|gotten|getting", "eat": "eat|eats|ate|eaten|eating", "take": "take|takes|took|taken|taking",
       "beat": "beat|beats|beating", "cut": "cut|cuts|cutting", "my": "my|your|his|her|our|their"}


def blank(ex, disp):
    """câu ví dụ với cụm đáp án thay bằng ____ (chấp nhận đuôi -s/-ed/-ing)."""
    ws = [x for x in re.findall(r"[A-Za-z']+", re.sub(r"\(.*?\)", " ", disp)) if not re.match(r"^(sth|sb|sb's|one's)$", x, re.I)]
    if not ws:
        return None
    pat = r"[\s\-]+(?:\w+[\s\-]+)?".join(f"(?:{IRR[w.lower()]})" if w.lower() in IRR else (re.escape(w[:-1]) + r"\w*" if len(w) >= 4 else re.escape(w)) for w in ws)
    m = re.search(rf"\b{pat}\b", ex, re.I)
    if not m:
        return None
    return ex[:m.start()] + "_" * min(14, max(4, len(m.group()))) + ex[m.end():]


def read_words(path):
    meta, words = {}, []
    for ln in open(path, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip():
            continue
        if ln.startswith("#"):
            k, _, v = ln[1:].partition("=")
            meta[k.strip()] = v.strip()
            continue
        p = [x.strip() for x in ln.split("|")]
        if len(p) < 7:
            sys.exit(f"Thiếu cột (cần 7): {ln}")
        disp, typ, band, pos, en, vi, ex = p[:7]
        img = p[7] if len(p) > 7 else ""
        gap = blank(ex, disp)
        if not gap:
            sys.exit(f"Câu ví dụ không chứa '{disp}': {ex}")
        if len(ex.split()) > 12:
            sys.exit(f"Câu ví dụ dài quá 12 từ: {ex}")
        if typ not in ("Vocab", "Phrasal verb", "Idiom", "Collocation"):
            sys.exit(f"type sai: {typ}")
        ans = re.sub(r"[^A-Za-z]", "", disp).upper()
        for part in re.findall(r"[A-Za-z]{4,}", disp):
            if part.lower() in en.lower():
                sys.exit(f"Gợi ý tiếng Anh lộ đáp án '{part}': {en}")
        words.append(dict(ans=ans, disp=disp, type=typ, band=band, pos=pos, en=en, vi=vi, ex=gap, imgpath=img))
    if not 5 <= len(words) <= 8:
        sys.exit(f"Cần 5–8 từ, đang có {len(words)}")
    return meta, words


def pptx_pics(files, words):
    """Lấy ảnh nằm cạnh thẻ từ trong PPT (thẻ có dòng đầu bắt đầu bằng đúng từ / cụm)."""
    from pptx import Presentation
    found = {}
    for f in files:
        for s in Presentation(f).slides:
            pics = [sh for sh in s.shapes if sh.shape_type == 13]
            if not pics:
                continue
            for t in s.shapes:
                if not (t.has_text_frame and t.text_frame.text.strip()):
                    continue
                head = t.text_frame.text.split("\n")[0].strip().lower()
                for w in words:
                    d = w["disp"].lower()
                    if w["disp"] not in found and (head == d or re.match(re.escape(d) + r"\s+\d", head)):
                        pc = min(pics, key=lambda q: abs(q.top - t.top) + abs(q.left - t.left))
                        found[w["disp"]] = pc.image.blob
    return found


def layout(words, tries=4000):
    W = [w["ans"] for w in words]
    best = None
    for seed in range(tries):
        rnd = random.Random(seed)
        order = sorted(W, key=len, reverse=True)
        rest = order[1:]
        rnd.shuffle(rest)
        g, pl = {}, []

        def put(w, r, c, d):
            for i, ch in enumerate(w):
                g[(r, c + i) if d == "A" else (r + i, c)] = ch

        def ok(w, r, c, d):
            dr, dc = (0, 1) if d == "A" else (1, 0)
            if g.get((r - dr, c - dc)) or g.get((r + dr * len(w), c + dc * len(w))):
                return -1
            n = 0
            for i, ch in enumerate(w):
                rr, cc = r + dr * i, c + dc * i
                x = g.get((rr, cc))
                if x:
                    if x != ch:
                        return -1
                    n += 1
                elif g.get((rr + dc, cc + dr)) or g.get((rr - dc, cc - dr)):
                    return -1
            return n

        put(order[0], 0, 0, "A")
        pl.append((order[0], 0, 0, "A"))
        pending = rest
        for _ in range(3):
            left = []
            for w in pending:
                cand = None
                for (r0, c0), ch in list(g.items()):
                    for i, wc in enumerate(w):
                        if wc != ch:
                            continue
                        for d in "AD":
                            r, c = (r0, c0 - i) if d == "A" else (r0 - i, c0)
                            s = ok(w, r, c, d)
                            if s > 0:
                                rs = [k[0] for k in g] + [r, r + (len(w) - 1 if d == "D" else 0)]
                                cs = [k[1] for k in g] + [c, c + (len(w) - 1 if d == "A" else 0)]
                                h, wd = max(rs) - min(rs) + 1, max(cs) - min(cs) + 1
                                sc = s * 60 - h * wd - abs(h * 1.6 - wd) * 6 + rnd.random()
                                if cand is None or sc > cand[0]:
                                    cand = (sc, r, c, d)
                if cand:
                    put(w, *cand[1:])
                    pl.append((w,) + cand[1:])
                else:
                    left.append(w)
            pending = left
        if pending:
            continue
        rs = [k[0] for k in g]
        cs = [k[1] for k in g]
        h, wd = max(rs) - min(rs) + 1, max(cs) - min(cs) + 1
        # khung trái của slide ~700×600: ưu tiên ô to (ít hàng / cột)
        cell = min(600 / h, 700 / wd)
        sc = -cell + len(g) * 0.05
        if best is None or sc < best[0]:
            best = (sc, pl, min(rs), min(cs), h, wd)
    if not best:
        sys.exit("Không xếp được ô chữ: đổi 1 từ khác có chữ cái chung nhiều hơn.")
    _, pl, r0, c0, h, wd = best
    pl = [(w, r - r0, c - c0, d) for w, r, c, d in pl]
    starts = sorted(set((r, c) for _, r, c, _ in pl))
    num = {p: i + 1 for i, p in enumerate(starts)}
    return h, wd, [(w, r, c, d, num[(r, c)]) for w, r, c, d in pl]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("words")
    ap.add_argument("--pptx", nargs="*", default=[])
    ap.add_argument("--out", help="file HTML ra, mặc định <id>.html ở thư mục hiện tại")
    ap.add_argument("--shot", help="ảnh PNG 1280×720 cho slide")
    a = ap.parse_args()
    meta, words = read_words(a.words)
    from PIL import Image
    pics = pptx_pics(a.pptx, [w for w in words if not w["imgpath"]]) if a.pptx else {}
    h, wd, pl = layout(words)
    by = {w["ans"]: w for w in words}
    out = []
    for ans, r, c, d, n in pl:
        w = by[ans]
        blob = open(w["imgpath"], "rb").read() if w["imgpath"] else pics.get(w["disp"])
        if not blob:
            sys.exit(f"Thiếu ảnh cho '{w['disp']}' (ghi đường dẫn ở cột 6 hoặc thêm --pptx)")
        im = Image.open(io.BytesIO(blob)).convert("RGBA").resize((160, 160), Image.LANCZOS)
        bio = io.BytesIO()
        im.save(bio, "PNG", optimize=True)
        enum = "(" + ",".join(str(len(x)) for x in re.findall(r"[A-Za-z]+", w["disp"])) + ")"
        out.append(dict(ans=ans, disp=w["disp"], r=r, c=c, d=d, n=n, type=w["type"], band=w["band"],
                        pos=w["pos"], en=w["en"], vi=w["vi"], ex=w["ex"], enum=enum,
                        img="data:image/png;base64," + base64.b64encode(bio.getvalue()).decode()))
    data = dict(id=meta.get("id", ""), sub=meta.get("sub", ""), h=h, w=wd, words=out)
    tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "crossword", "template.html"), encoding="utf-8").read()
    html = tpl.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False), 1)
    dst = a.out or (data["id"] + ".html")
    open(dst, "w", encoding="utf-8").write(html)
    grid = [["."] * wd for _ in range(h)]
    for o in out:
        for i, ch in enumerate(o["ans"]):
            rr, cc = (o["r"], o["c"] + i) if o["d"] == "A" else (o["r"] + i, o["c"])
            grid[rr][cc] = ch
    print("\n".join(" ".join(x) for x in grid))
    print(f"{h}×{wd} · {len(out)} từ · từ số 1 = {[o['disp'] for o in out if o['n'] == 1]} → {dst}")
    if a.shot:
        tmp = os.path.abspath(dst)
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1280, "height": 720})
            pg.goto("file://" + tmp)
            pg.wait_for_timeout(1500)
            pg.screenshot(path=a.shot)
            b.close()
        print("ảnh slide:", a.shot)


if __name__ == "__main__":
    main()
