#!/usr/bin/env python3
"""Build each course syllabus from its syllabus.md: web page, PDF and Word.

Edit <course>/syllabus.md, then run:
    python3 tools/make-syllabus.py

Writes syllabus.html, syllabus.pdf and syllabus.docx beside the source. The PDF
is printed with Google Chrome. Nothing needs installing with pip.

The Markdown handled is only what the syllabi use: three heading levels, "- "
bullets (one level of nesting), "1." lists, "> " quotes, **bold**, *italic*
and [links](url).
"""
import html
import pathlib
import re
import subprocess
import tempfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = "D.I. von Briesen's Dapper Innovative Vicuña Buck"
COURSES = {
    "itsc1110": ("ITSC1110", "Introduction to Computer Science Principles"),
    "itis3135": ("ITIS3135", "Front-End Web Application Development"),
}
INLINE = re.compile(r"\*\*(.+?)\*\*|\*(.+?)\*|\[([^\]]+)\]\(([^)]+)\)")


def parse(text):
    """Turn the source into (kind, level, text) blocks."""
    blocks = []
    for line in text.splitlines():
        if not line.strip():
            continue
        if m := re.match(r"(#{1,3}) (.*)", line):
            blocks.append(("heading", len(m[1]), m[2]))
        elif m := re.match(r"( *)- (.*)", line):
            blocks.append(("bullet", len(m[1]) // 2, m[2]))
        elif m := re.match(r"\d+\. (.*)", line):
            blocks.append(("number", 0, m[1]))
        elif line.startswith("> "):
            blocks.append(("quote", 0, line[2:]))
        else:
            blocks.append(("paragraph", 0, line))
    return blocks


def runs(text, bold=False, italic=False):
    """Split a line into (text, bold, italic, url) pieces."""
    out, pos = [], 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            out.append((text[pos:m.start()], bold, italic, None))
        if m[1] is not None:
            out += runs(m[1], True, italic)
        elif m[2] is not None:
            out += runs(m[2], bold, True)
        else:
            out.append((m[3], bold, italic, m[4]))
        pos = m.end()
    if pos < len(text):
        out.append((text[pos:], bold, italic, None))
    return out


# ---------------------------------------------------------------- HTML

def inline_html(text):
    out = []
    for piece, bold, italic, url in runs(text):
        piece = html.escape(piece, quote=False)
        if url:
            piece = f'<a href="{html.escape(url)}">{piece}</a>'
        if italic:
            piece = f"<em>{piece}</em>"
        if bold:
            piece = f"<strong>{piece}</strong>"
        out.append(piece)
    return "".join(out)


def body_html(blocks, shift):
    """shift moves "##" down so the page keeps one h1 and one h2."""
    out, stack = [], []

    def close(depth):
        while len(stack) > depth:
            out.append(f"</li></{stack.pop()}>")

    for kind, level, text in blocks:
        if kind in ("bullet", "number"):
            tag = "ul" if kind == "bullet" else "ol"
            close(level + 1)
            if len(stack) == level + 1:
                out.append("</li>")
            else:
                out.append(f"<{tag}>")
                stack.append(tag)
            out.append(f"<li>{inline_html(text)}")
            continue
        close(0)
        if kind == "heading":
            if level > 1:
                out.append(f"<h{level + shift}>{inline_html(text)}</h{level + shift}>")
        elif kind == "quote":
            out.append(f"<blockquote><p>{inline_html(text)}</p></blockquote>")
        else:
            out.append(f"<p>{inline_html(text)}</p>")
    close(0)
    return "\n".join("      " + line for line in out)


PAGE = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{site} | {code} | Syllabus</title>
    <link rel="stylesheet" href="../styles/default.css" />
    <link rel="icon" type="image/svg+xml" href="../images/favicon.svg" />
    <script
      src="https://lint.page/kit/4d0fe3.js"
      crossorigin="anonymous"
    ></script>
  </head>
  <body>
    <!-- Built by tools/make-syllabus.py from syllabus.md. Edit that, not this.
         classes below are styling hooks with no semantic element available:
         site-header/site-footer match the shared stylesheet's landmark rules,
         home-logo and home-logo-end size the two facing vicuñas, and mirrored
         (on a span) flips the second camel so the pair faces inward -->
    <header class="site-header">
      <h1>
        <a href="../index.html" class="home-logo"
          ><img
            src="../images/vicuna.svg"
            alt="Camelid Software vicuña logo - instructor's teaching site"
            width="40"
            height="40"
        /></a>
        {site} | {code}
        <img
          class="home-logo-end"
          src="../images/vicuna.svg"
          alt=""
          width="40"
          height="40"
        />
      </h1>
      <p class="tagline"><em>{name}</em></p>
      <nav aria-label="{code}">
        <a href="index.html">Home</a>
        <a href="assignments.html">Assignments</a>
        <a href="syllabus.html">Syllabus</a>
        <a href="faq.html">FAQ</a>
        <a href="../index.html">Teaching</a>
      </nav>
    </header>

    <main>
      <h2>Syllabus</h2>
      <p>
        Download:
        <a href="syllabus.pdf">PDF</a> &bull;
        <a href="syllabus.docx">Word</a>
      </p>

{body}
    </main>

    <footer class="site-footer">
      <p>
        <span class="mirrored">&#128042;</span> This site is a Camelid Software
        Production, who'd-wanna-copy-this 2026 &#128043;
      </p>
      <p>
        <em
          >If you keep on doin' what you've been doin' yer gonna keep on
          gettin' what you've been gettin!</em
        >
      </p>
    </footer>
    <script src="../tools/standards-check.js" defer data-mode="general"></script>
  </body>
</html>
"""

PRINT = """<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><title>{title}</title><style>
@page {{ size: letter; margin: 0.8in; }}
body {{ font: 11pt/1.4 Helvetica, Arial, sans-serif; color: #000; margin: 0; }}
h1 {{ font-size: 18pt; }} h2 {{ font-size: 14pt; margin-top: 1.2em; }}
h3 {{ font-size: 12pt; }} h2, h3 {{ break-after: avoid; }}
a {{ color: #0b4f8a; }} blockquote {{ margin: 0 0 0 1em; }}
</style></head><body>
<h1>{heading}</h1>
{body}
</body></html>
"""


def write_pdf(blocks, path):
    title = blocks[0][2]
    page = PRINT.format(title=html.escape(title), heading=inline_html(title),
                        body=body_html(blocks, 0))
    with tempfile.TemporaryDirectory() as folder:
        source = pathlib.Path(folder) / "print.html"
        source.write_text(page, encoding="utf-8")
        subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--user-data-dir={folder}/profile", f"--print-to-pdf={path}",
             source.as_uri()],
            check=True, capture_output=True, timeout=90)


# ---------------------------------------------------------------- Word

def x(text):
    return html.escape(text, quote=True)


def write_docx(blocks, path):
    links, paragraphs = [], []

    def run(piece, bold, italic, url):
        props = ("<w:b/>" if bold else "") + ("<w:i/>" if italic else "")
        if url:
            props = '<w:rStyle w:val="Hyperlink"/>' + props
        xml = (f"<w:r><w:rPr>{props}</w:rPr>"
               f'<w:t xml:space="preserve">{x(piece)}</w:t></w:r>')
        if url:
            links.append(url)
            xml = f'<w:hyperlink r:id="link{len(links)}">{xml}</w:hyperlink>'
        return xml

    for kind, level, text in blocks:
        props = ""
        if kind == "heading":
            style = "Title" if level == 1 else f"Heading{level - 1}"
            props = f'<w:pStyle w:val="{style}"/>'
        elif kind in ("bullet", "number"):
            number = 1 if kind == "bullet" else 2
            props = (f'<w:pStyle w:val="ListParagraph"/><w:numPr>'
                     f'<w:ilvl w:val="{level}"/><w:numId w:val="{number}"/></w:numPr>')
        elif kind == "quote":
            props = '<w:ind w:left="720"/>'
        body = "".join(run(*piece) for piece in runs(text))
        paragraphs.append(f"<w:p><w:pPr>{props}</w:pPr>{body}</w:p>")

    ns = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
    head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    package = "http://schemas.openxmlformats.org/package/2006"
    office = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    word = "application/vnd.openxmlformats-officedocument.wordprocessingml"

    def style(name, label, size, bold=True, outline=None, extra=""):
        level = f'<w:outlineLvl w:val="{outline}"/>' if outline is not None else ""
        return (f'<w:style w:type="paragraph" w:styleId="{name}"><w:name w:val="{label}"/>'
                f'<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
                f'<w:pPr><w:keepNext/><w:spacing w:before="240" w:after="120"/>{level}{extra}</w:pPr>'
                f'<w:rPr>{"<w:b/>" if bold else ""}<w:sz w:val="{size}"/></w:rPr></w:style>')

    styles = (
        f"{head}<w:styles {ns}>"
        '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>'
        '<w:sz w:val="22"/><w:lang w:val="en-US"/></w:rPr></w:rPrDefault>'
        '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
        + style("Title", "Title", 36)
        + style("Heading1", "heading 1", 28, outline=0)
        + style("Heading2", "heading 2", 24, outline=1)
        + '<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/>'
          '<w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="40"/></w:pPr></w:style>'
          '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
          '<w:rPr><w:color w:val="0B4F8A"/><w:u w:val="single"/></w:rPr></w:style></w:styles>')

    def levels(form, marks):
        return "".join(
            f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="{form}"/>'
            f'<w:lvlText w:val="{mark}"/><w:pPr><w:ind w:left="{720 * (i + 1)}" w:hanging="360"/></w:pPr></w:lvl>'
            for i, mark in enumerate(marks))

    numbering = (
        f"{head}<w:numbering {ns}>"
        f'<w:abstractNum w:abstractNumId="1">{levels("bullet", ["•", "◦"])}</w:abstractNum>'
        f'<w:abstractNum w:abstractNumId="2">{levels("decimal", ["%1.", "%2."])}</w:abstractNum>'
        '<w:num w:numId="1"><w:abstractNumId w:val="1"/></w:num>'
        '<w:num w:numId="2"><w:abstractNumId w:val="2"/></w:num></w:numbering>')

    margins = ('<w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1152" w:right="1152" '
               'w:bottom="1152" w:left="1152" w:header="720" w:footer="720" w:gutter="0"/></w:sectPr>')
    parts = {
        "[Content_Types].xml":
            f'{head}<Types xmlns="{package}/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            f'<Override PartName="/word/document.xml" ContentType="{word}.document.main+xml"/>'
            f'<Override PartName="/word/styles.xml" ContentType="{word}.styles+xml"/>'
            f'<Override PartName="/word/numbering.xml" ContentType="{word}.numbering+xml"/></Types>',
        "_rels/.rels":
            f'{head}<Relationships xmlns="{package}/relationships">'
            f'<Relationship Id="rId1" Type="{office}/officeDocument" Target="word/document.xml"/></Relationships>',
        "word/document.xml":
            f"{head}<w:document {ns}><w:body>{''.join(paragraphs)}{margins}</w:body></w:document>",
        "word/styles.xml": styles,
        "word/numbering.xml": numbering,
        "word/_rels/document.xml.rels":
            f'{head}<Relationships xmlns="{package}/relationships">'
            f'<Relationship Id="styles" Type="{office}/styles" Target="styles.xml"/>'
            f'<Relationship Id="numbering" Type="{office}/numbering" Target="numbering.xml"/>'
            + "".join(
                f'<Relationship Id="link{i}" Type="{office}/hyperlink" Target="{x(url)}" TargetMode="External"/>'
                for i, url in enumerate(links, 1))
            + "</Relationships>",
    }
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as document:
        for name, content in parts.items():
            document.writestr(name, content)


def main():
    for folder, (code, name) in COURSES.items():
        source = ROOT / folder / "syllabus.md"
        blocks = parse(source.read_text(encoding="utf-8"))
        page = PAGE.format(site=SITE, code=code, name=name, body=body_html(blocks, 1))
        source.with_suffix(".html").write_text(page, encoding="utf-8")
        write_docx(blocks, source.with_suffix(".docx"))
        write_pdf(blocks, source.with_suffix(".pdf"))
        print(f"built {folder}/syllabus.html, .docx, .pdf")


if __name__ == "__main__":
    main()
