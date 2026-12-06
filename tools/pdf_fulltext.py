"""Make the "Full text" section of an article page from its published PDF (one- or two-column MycoIndia layout).

    python tools/pdf_fulltext.py 202405            # reads pdf/mycoindia-2024-05.pdf
    python tools/pdf_fulltext.py --all

Needs: pip install pymupdf pillow
Writes data/fulltext/<id>.html (headings, paragraphs with italics, figures with captions, references)
and assets/fulltext/<id>/*.webp. The front matter (title, authors, abstract, citation, dates) is skipped
because the article page shows it from data/articles.json. Always look at the result: PDF extraction is
never perfect, and tables are left to the PDF.
"""
import html
import io
import json
import os
import re
import sys

import pymupdf
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
END_PUNCT = tuple('.!?:;)"”')
FRONT = re.compile(r"^(Citation|Received|Handling Editor|Reviewers|Copyright|Keywords|Abstract|Email|\*?Corresponding)", re.I)


SYMBOL = {0x61: "α", 0x62: "β", 0x67: "γ", 0x64: "δ", 0x6d: "µ", 0xb0: "°", 0xb1: "±",
          0x2d: "−", 0xb4: "×", 0xa3: "≤", 0xb3: "≥", 0x7e: "~"}


def span_html(sp):
    txt = "".join(SYMBOL.get(ord(ch) - 0xF000, ch) if 0xF000 <= ord(ch) <= 0xF0FF else ch for ch in sp["text"])
    t = html.escape(txt)
    if (sp["flags"] & 2 or "Italic" in sp["font"]) and "Symbol" not in sp["font"]:
        t = "<i>%s</i>" % t if t.strip() else t
    return t


def block_info(b):
    """Text (with <i>), plain text, bold share and size of a text block."""
    lines, plain_lines, bold, total, sizes = [], [], 0, 0, []
    for ln in b["lines"]:
        parts = []
        for sp in ln["spans"]:
            parts.append(span_html(sp))
            n = len(sp["text"].strip())
            total += n
            sizes.append(sp["size"])
            if sp["flags"] & 16 or "Bold" in sp["font"]:
                bold += n
        lines.append("".join(parts))
        plain_lines.append("".join(sp["text"] for sp in ln["spans"]))
    return lines, plain_lines, (bold / total if total else 0), (max(sizes) if sizes else 0)


def join_lines(lines):
    out = ""
    for ln in lines:
        ln = ln.rstrip()
        if not ln.strip():
            continue
        if out.endswith("-") and not out.endswith(" -") and re.match(r"^(<i>)?[a-z]", ln.strip()):
            out = out[:-1] + ln.lstrip()
        else:
            out = (out + " " + ln.strip()) if out else ln.strip()
    out = re.sub(r"</i>(\s*)<i>", r"\1", out)
    return re.sub(r"\s+", " ", out).strip()


def columns(page, blocks):
    """Sort blocks: two-column pages read the left column first."""
    w = page.rect.width
    body = [b for b in blocks if b["bbox"][2] - b["bbox"][0] < w * 0.6]
    two = len(body) > 2 and any(b["bbox"][0] > w * 0.45 for b in body)
    if not two:
        return sorted(blocks, key=lambda b: (round(b["bbox"][1]), b["bbox"][0]))
    full = lambda b: b["bbox"][2] - b["bbox"][0] >= w * 0.6
    return sorted(blocks, key=lambda b: (0 if full(b) and b["bbox"][1] < 200 else 1, 0 if b["bbox"][0] < w * 0.45 else 1, b["bbox"][1]))


def extract(aid):
    pdf = os.path.join(ROOT, "pdf", "mycoindia-%s-%s.pdf" % (aid[:4], aid[4:]))
    doc = pymupdf.open(pdf)
    imgdir = os.path.join(ROOT, "assets", "fulltext", aid)
    os.makedirs(imgdir, exist_ok=True)
    items = []  # ("h"|"p"|"fig"|"cap"|"ref", text)
    nfig = 0
    in_copy = False
    refs_mode = False
    for pno, page in enumerate(doc):
        W, H = page.rect.width, page.rect.height
        # tables: saved as images (their text is skipped)
        tabs = []
        try:
            tabs = [t.bbox for t in page.find_tables().tables if (t.bbox[2] - t.bbox[0]) > 120 and (t.bbox[3] - t.bbox[1]) > 40
                    and not any(k in page.get_text("text", clip=t.bbox) for k in ("Copyright", "Citation:", "Received:"))]
        except Exception:
            pass
        intab = lambda bb: any(bb[0] >= t[0] - 3 and bb[2] <= t[2] + 3 and bb[1] >= t[1] - 3 and bb[3] <= t[3] + 3 for t in tabs)
        entries = []  # (bbox, kind, payload)
        for t in tabs:
            entries.append((t, "img", None))
        for b in page.get_text("dict")["blocks"]:
            if b["type"] == 1:
                if b["bbox"][1] < 55 or b["bbox"][3] > H - 50:
                    continue
                if (b["bbox"][2] - b["bbox"][0]) >= 60 and (b["bbox"][3] - b["bbox"][1]) >= 40 and not intab(b["bbox"]):
                    entries.append((b["bbox"], "img", None))
                continue
            for ln in b["lines"]:
                if not "".join(sp["text"] for sp in ln["spans"]).strip() or intab(ln["bbox"])                         or ln["bbox"][1] < 55 or ln["bbox"][3] > H - 40:
                    continue
                entries.append((ln["bbox"], "line", ln))
        entries.sort(key=lambda e: (round(e[0][1]), e[0][0]))
        # justified text: pieces of one printed line come as separate "lines" at the same height
        merged = []
        for e in entries:
            m = merged[-1] if merged else None
            if m and e[1] == "line" and m[1] == "line" and abs(e[0][1] - m[0][1]) < 2.5 and 0 <= e[0][0] - m[0][2] < 20:
                ln = {"bbox": (m[0][0], min(m[0][1], e[0][1]), e[0][2], max(m[0][3], e[0][3])),
                      "spans": m[2]["spans"] + [dict(e[2]["spans"][0], text=" " + e[2]["spans"][0]["text"])] + e[2]["spans"][1:]}
                merged[-1] = (ln["bbox"], "line", ln)
            else:
                merged.append(e)
        entries = merged
        narrow = [e for e in entries if e[1] == "line" and (e[0][2] - e[0][0]) < W * 0.55]
        two = sum(1 for e in narrow if e[0][0] > W * 0.45) > 5

        # first pages: the front-matter box (citation, dates, copyright) ends a top band read before the body
        band = max([e[0][3] for e in entries if e[1] == "line" and re.search(
            r"these terms|^Copyright|Handling Editor|Published:", "".join(sp["text"] for sp in e[2]["spans"]).strip())] or [0]) \
            if pno <= 1 else 0

        def key(e):
            x0, y0, x1, y1 = e[0]
            top = 0 if y0 < band else 1
            if not two:
                return (top, 0, 0, round(y0), x0)
            if (x1 - x0) > W * 0.6:  # full width: before the columns if near the top, else after
                return (top, 0 if y0 < H * 0.3 else 2, 0, y0, 0)
            return (top, 1, 0 if x0 < W * 0.45 else 1, round(y0), x0)
        entries.sort(key=key)

        para, prev = [], None

        def flush():
            if para:
                items.append(("p", join_lines(para)))
                para.clear()
        for bb, kind, ln in entries:
            if kind == "img":
                flush()
                pix = page.get_pixmap(clip=pymupdf.Rect(bb), dpi=170)
                im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
                if im.width > 1400:
                    im = im.resize((1400, round(im.height * 1400 / im.width)))
                nfig += 1
                name = "fig%02d.webp" % nfig
                im.save(os.path.join(imgdir, name), "WEBP", quality=82)
                items.append(("fig", "/assets/fulltext/%s/%s" % (aid, name), im.width, im.height))
                prev = None
                continue
            h = "".join(span_html(sp) for sp in ln["spans"])
            pl = re.sub(r"\s+", " ", "".join(sp["text"] for sp in ln["spans"])).strip()
            if re.fullmatch(r"\d{1,3}", pl) or pl.startswith(("MycoIndia https", "MycoIndia Journal of Indian Fungi")) \
                    or re.match(r"^MycoIndia, Volume \d", pl):
                continue
            if pno <= 1 and (in_copy or re.search(r"^Copyright|Handling Editor|Reviewers:|Published:|these terms", pl)):
                in_copy = bool(re.search(r"^Copyright", pl)) or (in_copy and not re.search(r"terms\.?$", pl))
                para.clear()
                items.append(("front", pl))
                prev = None
                continue
            n = sum(len(sp["text"].strip()) for sp in ln["spans"]) or 1
            bold = sum(len(sp["text"].strip()) for sp in ln["spans"] if sp["flags"] & 16 or "Bold" in sp["font"]) / n
            lh = bb[3] - bb[1]
            gap = (bb[1] - prev[3]) if prev and abs(bb[0] - prev[0]) < W * 0.3 else 99
            if bold > 0.8 and len(pl) < 100 and not pl.endswith((".", ",", ";", ":")) and not re.match(r"^(Fig|Table)", pl)                     and (bold > 0.98 or not re.search(r":\s+\S", pl)):
                flush()
                if items and items[-1][0] == "h" and 0 <= gap < lh * 0.8 and not re.match(r"^\d", pl):
                    items[-1] = ("h", items[-1][1] + " " + pl)  # heading wrapped over two lines
                else:
                    items.append(("h", pl))
                refs_mode = bool(re.match(r"^(\d+\.\s*)?(References?|Literature cited)$", items[-1][1], re.I))
                prev = bb
                continue
            if refs_mode:
                last = re.sub(r"<[^>]+>", "", para[-1]).strip() if para else ""
                if para and (gap > lh * 0.6 or (re.search(r"[.\d/)]$", last) and re.match(r"^[A-ZÀ-ſ][\wÀ-ſ'\-]+,?\s+[A-Z]", pl)
                                                 and bb[0] <= prev[0] + 1)):
                    items.append(("ref", join_lines(para)))
                    para.clear()
                para.append(h)
                prev = bb
                continue
            if para and gap > lh * 0.55:
                flush()
            para.append(h)
            prev = bb
        if para and refs_mode:
            items.append(("ref", join_lines(para)))
            para.clear()
        flush()
    # captions
    items = [("cap", it[1]) if it[0] == "p" and re.match(r"^(Fig\.?|Figure|Table)\s*\d", re.sub(r"<[^>]+>", "", it[1])) else it for it in items]
    if os.environ.get("FTDEBUG"): print([(i, it[1][:60]) for i, it in enumerate(items) if it[0] == "front"], len(items))
    last_front = max((i for i, it in enumerate(items) if it[0] == "front"), default=-1)
    items = [it for it in items[last_front + 1:] if it[0] != "front"]
    # merge paragraphs split across columns/pages; references become one item each
    out, in_refs = [], False
    for it in items:
        if it[0] == "h":
            in_refs = bool(re.match(r"^(\d+\.\s*)?(References|Literature cited)", it[1], re.I))
        if it[0] == "p" and out and out[-1][0] == "p" and not re.sub(r"<[^>]+>", "", out[-1][1]).rstrip().endswith(END_PUNCT) \
                and not in_refs:
            out[-1] = ("p", out[-1][1] + " " + it[1])
            continue
        out.append(it)
    parts, refs = [], []
    in_refs = False
    for it in out:
        if it[0] == "h":
            if in_refs and refs:
                parts.append('<ol class="refs">%s</ol>' % "".join("<li>%s</li>" % r for r in refs))
                refs = []
            in_refs = bool(re.match(r"^(\d+\.\s*)?(References?|Literature cited)$", it[1], re.I))
            hid = "ft-" + re.sub(r"[^a-z0-9]+", "-", it[1].lower()).strip("-")[:50]
            parts.append('<h2 id="%s">%s</h2>' % (hid, it[1]))
        elif it[0] == "fig":
            parts.append('<figure><img src="%s" width="%d" height="%d" loading="lazy" alt=""></figure>' % it[1:])
        elif it[0] == "cap":
            if parts and parts[-1].startswith("<figure>"):
                parts[-1] = parts[-1].replace("</figure>", "<figcaption>%s</figcaption></figure>" % it[1])
            else:
                parts.append('<p class="caption">%s</p>' % it[1])
        elif it[0] == "ref" or in_refs:
            refs.append(it[1])
        else:
            parts.append("<p>%s</p>" % it[1])
    if refs:
        parts.append('<ol class="refs">%s</ol>' % "".join("<li>%s</li>" % r for r in refs))
    frag = "".join(parts)
    frag = re.sub(r'<h2 id="ft-abstract">Abstract</h2>.*?(?=<h2)', "", frag, flags=re.S)  # shown from articles.json
    os.makedirs(os.path.join(ROOT, "data", "fulltext"), exist_ok=True)
    open(os.path.join(ROOT, "data", "fulltext", aid + ".html"), "w", encoding="utf-8", newline="\n").write(frag)
    print("%s: %d headings, %d paragraphs, %d figures, %d chars" % (
        aid, frag.count("<h2"), frag.count("<p>"), frag.count("<figure>"), len(frag)))


if __name__ == "__main__":
    ids = [a["id"] for a in json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))] \
        if sys.argv[1:] == ["--all"] else sys.argv[1:]
    for i in ids:
        extract(i)
