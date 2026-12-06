"""One-time import: turn the saved Google Sites pages (source/google-sites-html/*.html)
into clean HTML fragments in data/pages/ (h2 headings, paragraphs, lists, bold, italics, links).

After the switch-over, data/pages/ is the source of truth and this script is not needed.
"""
import html
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "source", "google-sites-html")
OUT = os.path.join(ROOT, "data", "pages")
sys.stdout.reconfigure(encoding="utf-8")

PAGES = {  # saved file -> data/pages name
    "home": "home",
    "about-mycoindia__journal-information": "about-mycoindia--journal-information",
    "about-mycoindia__editorial-processes": "about-mycoindia--editorial-processes",
    "about-mycoindia__ethical-standards": "about-mycoindia--ethical-standards",
    "about-mycoindia__author-guidelines": "about-mycoindia--author-guidelines",
    "about-mycoindia__guidelines-for-reviewers": "about-mycoindia--guidelines-for-reviewers",
    "about-mycoindia__guidelines-for-editors": "about-mycoindia--guidelines-for-editors",
    "editorial-board": "editorial-board",
    "contact-us": "contact-us",
    "updates": "updates",
}


def span(m):
    attrs, inner = m.group(1), m.group(2)
    st = re.search(r'style="([^"]*)"', attrs)
    st = st.group(1) if st else ""
    if "font-style: italic" in st:
        inner = "<i>%s</i>" % inner
    if re.search(r"font-weight: (700|bold)", st):
        inner = "<b>%s</b>" % inner
    return inner


def clean_inline(h):
    h = re.sub(r"<span([^>]*)>(.*?)</span>", span, h, flags=re.S)
    h = re.sub(r"<span[^>]*>|</span>", "", h)

    def link(m):
        href = re.search(r'href="([^"]*)"', m.group(1))
        href = html.unescape(href.group(1)) if href else ""
        g = re.search(r"[?&]q=([^&]+)", href) if "google.com/url" in href else None
        if g:
            href = urllib.parse.unquote(g.group(1))
        href = href.replace("https://www.mycoindia.org", "") or "/"
        return '<a href="%s">%s</a>' % (html.escape(href, quote=True), m.group(2))
    h = re.sub(r"<a([^>]*)>(.*?)</a>", link, h, flags=re.S)
    h = re.sub(r"<(?!/?(?:a|b|i|br)\b)[^>]+>", "", h)  # keep only a, b, i, br
    h = re.sub(r"</b>(\s*)<b>", lambda m: m.group(1), h)
    h = re.sub(r"</i>(\s*)<i>", lambda m: m.group(1), h)
    h = re.sub(r"<b>(\s*)</b>|<i>(\s*)</i>", lambda m: (m.group(1) or "") + (m.group(2) or ""), h)
    h = h.replace("\xa0", " ")
    return h


def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


def convert(src):
    s = open(os.path.join(SRC, src + ".html"), encoding="utf-8").read()
    s = s[s.find("<body"):]
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", s, flags=re.S)
    out, in_list = [], False
    for m in re.finditer(r'<(p|li)\b([^>]*class="zfr3Q[^"]*"[^>]*)>(.*?)</\1>', s, re.S):
        tag, body = m.group(1), clean_inline(m.group(3))
        if "Copyright" in plain(body) and "All Rights Reserved" in plain(body):
            continue
        if tag == "li":
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>%s</li>" % re.sub(r"(<br>\s*)+$", "", body).strip())
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        # move line breaks out of bold/link ends, split bold runs at their line breaks
        for _ in range(3):
            body = re.sub(r"(<br>\s*)+</(b|a|i)>", lambda m: "</%s><br>" % m.group(2), body)
            body = re.sub(r"<b>([^<]*)<br>", lambda m: "<b>%s</b><br><b>" % m.group(1), body)
        body = re.sub(r"<b>\s*</b>", "", body)
        for seg in re.split(r"(?:<br>\s*){2,}", body):
            lines = [x.strip() for x in re.split(r"<br>", seg)]
            para = []
            for ln in lines:
                if not plain(ln):
                    continue
                if re.fullmatch(r"<b>[^<]{2,90}</b>", ln) and not plain(ln).endswith((".", ":")):
                    if para:
                        out.append("<p>%s</p>" % "<br>".join(para))
                        para = []
                    out.append("<h2>%s</h2>" % plain(ln))
                else:
                    para.append(ln)
            if para:
                out.append("<p>%s</p>" % "<br>".join(para))
    if in_list:
        out.append("</ul>")
    return "\n".join(out) + "\n"


def main():
    os.makedirs(OUT, exist_ok=True)
    for src, dst in PAGES.items():
        frag = convert(src)
        if dst == "editorial-board":  # one line per paragraph (name, then affiliation); e-mail lines dropped
            frag = re.sub(r"<p>(.*?)</p>", lambda m: "".join(
                "<p>%s</p>\n" % x.strip() for x in m.group(1).split("<br>")
                if plain(x) and not plain(x).startswith("Ema") and "@" not in plain(x) and plain(x) != "il:"), frag, flags=re.S)
        open(os.path.join(OUT, dst + ".html"), "w", encoding="utf-8", newline="\n").write(frag)
        print("%-45s %6d chars, %d headings" % (dst, len(frag), frag.count("<h2>")))


if __name__ == "__main__":
    main()
