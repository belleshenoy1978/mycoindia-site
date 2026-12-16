"""Write each article PDF's metadata (title, authors, subject, keywords) from data/articles.json, so search
engines and reference managers show the article, not an empty title and "ADMIN" (SEO, 16 Dec 2026: all 7 PDFs).
Only the document information is changed, never the pages. Run after adding a PDF; needs pypdf.

    python tools/pdf_metadata.py
"""
import json
import os
import re

from pypdf import PdfReader, PdfWriter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t or "")).strip()


def main():
    arts = json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))
    done = 0
    for a in arts:
        path = os.path.join(ROOT, "pdf", "mycoindia-%s-%s.pdf" % (a["id"][:4], a["id"][4:]))
        if not os.path.exists(path):
            continue
        kw = [plain(k) for k in a.get("keywords") or []]
        meta = {"/Title": plain(a["title"]), "/Author": "; ".join(a["authors"]),
                "/Subject": "%s. %s, MycoIndia – Journal of Indian Fungi. https://www.mycoindia.org/%s" % (
                    plain(a.get("label")), plain(a.get("type")), a["id"]),
                "/Keywords": "; ".join(kw) if kw else "MycoIndia; Indian fungi; mycology"}
        reader = PdfReader(path)
        old = {k: str(v) for k, v in (reader.metadata or {}).items()}
        if all(old.get(k) == v for k, v in meta.items()):
            continue
        w = PdfWriter(clone_from=reader)
        w.add_metadata({**old, **meta})
        tmp = path + ".tmp"
        with open(tmp, "wb") as fh:
            w.write(fh)
        os.replace(tmp, path)
        done += 1
        print("updated", os.path.basename(path))
    print(done, "PDFs updated")


if __name__ == "__main__":
    main()
