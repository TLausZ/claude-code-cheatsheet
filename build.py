"""Claude Code Cheatsheet.md -> .html -> .pdf (A4 hoch) via headless Chrome.
Aufruf: python3 build.py
ponytail: Mini-Markdown-Parser nur für das, was die Datei nutzt (#, ##, ###, Tabellen,
Codeblöcke, Absätze, `code`, **fett**, [link](url), [^1]). Bei mehr Syntax pandoc nehmen.
"""
import html, re, subprocess, sys
from pathlib import Path

SRC = Path(__file__).with_name("Claude Code Cheatsheet.md")
OUT_HTML, OUT_PDF = SRC.with_suffix(".html"), SRC.with_suffix(".pdf")
LOGO = SRC.with_name("claude-symbol.svg").read_text().replace(' class="w-full"', "")
# zwei Bewegungsboegen, gemeinsamer Mittelpunkt (20,20) = obere linke Ecke der Box, Radien 8 und 13
WIG = '<path d="M12.27 17.93A8 8 0 0 1 17.93 12.27M7.44 16.64A13 13 0 0 1 16.64 7.44"/>'
CTA = ('<div class="ctawrap"><a class="cta" href="https://www.linkedin.com/in/bitcoin-mentor">'
       f'<svg class="wig" viewBox="0 0 20 20">{WIG}</svg>'
       '<b>Mehr Claude-Tipps &amp; Tricks?</b>'
       '<span>Folge mir auf LinkedIn</span><code>linkedin.com/in/bitcoin-mentor</code></a></div>')
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@font-face { font-family: "Source Serif 4 Display"; font-weight: 700; src: url("fonts/SourceSerif4Display-Bold.woff2") format("woff2"); }  /* OFL, siehe fonts/ */
@page { size: A4 portrait; margin: 7mm 7mm 6mm; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font: 6.9pt/1.24 "Helvetica Neue", Arial, sans-serif; color: #222; }
code, pre { font-family: Menlo, Monaco, monospace; }
a { color: inherit; text-decoration: none; }
/* Kopf im selben Raster wie die Spalten: Untertitel endet buendig mit der mittleren Box */
header { display: grid; grid-template-columns: repeat(3, 1fr); column-gap: 4mm; align-items: baseline;
         border-bottom: 2px solid #D97757; padding-bottom: 1.5mm; margin-bottom: 2.2mm; }
.brand { grid-column: 1 / 3; display: flex; align-items: baseline; gap: 2.5mm; margin-right: 0.6mm; }
.brand > svg { width: 12mm; height: 12mm; flex: none; align-self: flex-start; margin: 0 auto -3.5mm 0; position: relative; z-index: 1; }
.brand > svg path { stroke: #fff; stroke-width: 10; stroke-linejoin: round; paint-order: stroke; }  /* weisser Rand: Linie wirkt unterbrochen */
header h1 { margin: 0; font: 700 20pt/1 "Source Serif 4 Display", Georgia, serif; white-space: nowrap; color: #222; }
header p { margin: 0; font-size: 7.4pt; color: #444; white-space: nowrap; }
header .legend { text-align: right; margin-right: 0.6mm; }  /* buendig mit der rechten Box */
.cols { column-count: 3; column-gap: 4mm; }
.panel { background: #fff; border-radius: 4px; border: 1px solid #d6d6d6; border-bottom: 2px solid #bdbdbd; margin: 0 0.6mm 2.6mm;
         padding: 0 2mm 1.4mm; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
h2 { margin: 0 -2mm 1mm; padding: 0.7mm 2.5mm; border-radius: 4px 4px 0 0; text-align: right;
     background: linear-gradient(#DE8565, #C96442); color: #fff; font-size: 9pt; font-weight: bold;
     display: flex; justify-content: space-between; align-items: center; }
h2 svg { width: 3.4mm; height: 3.4mm; fill: #fff; }
h2, h3, .lead { break-after: avoid; }
.colbreak { break-before: column; }
.term { display: block; width: calc(100% - 1.2mm); break-inside: avoid; margin: 11.4mm 0.6mm 0; }  /* von Hand: Unterkante buendig mit der mittleren Box */
.keep { break-inside: avoid; }
.intro { padding: 1.2mm 2.2mm; border-left: 1.2mm solid #D97757; font-size: 7.4pt; }
.intro p { margin: 0; }
.lead { margin: 0 0 1mm; color: #666; font-style: italic; }
h3 { margin: 1.3mm 0 0.3mm; font-size: 7.8pt; color: #111; }
table { width: 100%; border-collapse: collapse; }
thead { display: none; }
tr { break-inside: avoid; }
td { padding: 0.25mm 1.2mm 0.25mm 0; vertical-align: top; }
td:first-child code { color: #111; font-weight: bold; }
code { font-size: 6.4pt; overflow-wrap: break-word; }
p { margin: 0.8mm 0; }
pre { margin: 0.8mm 0; padding: 0.6mm 1.5mm; border-left: 0.8mm solid #D97757; background: #f6f4f3;
      font-size: 6.1pt; line-height: 1.25; white-space: pre-wrap; break-inside: avoid; }
mark { background: #f6cdb9; color: inherit; border-radius: 2px; padding: 0 0.4mm; }  /* Favoriten: ==`befehl`== im Markdown */
.ctawrap { break-inside: avoid; padding-top: CTA_TOP; }  /* CTA_TOP von Hand: Ecke unten links buendig mit Box in Spalte 1 */
/* Boegen als Teil der Box (drehen mit), per Negativ-Margin an die Ecke: Rand 0.6 + Padding 3 bzw. 5 mm.
   Kein position:absolute, das stoert Chromes Spaltenumbruch. */
.cta .wig { display: block; width: 6mm; height: 6mm; margin: -9.6mm 0 3.6mm -11.6mm; fill: none; stroke: #111; stroke-width: 2.4; stroke-linecap: round; }
/* Daumen (Feather Icons, MIT) als Hintergrundbild, 70 % Deckkraft */
.cta { display: block; width: 90mm; margin: 0 0 0 0.6mm; padding: 3mm 5mm;  /* ragt in Spalte 3 */ color: #111; line-height: 1.3; text-align: right; transform: rotate(-2deg);
       background: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-opacity='.7' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3'/></svg>") no-repeat left 3mm center / 20mm 20mm, linear-gradient(#EDA486, #DB8160) border-box;
       border: 0.6mm solid #c96a48; border-radius: 1.2mm; break-inside: avoid; }
.cta b { display: block; font-size: 12pt; line-height: 1.15; white-space: nowrap; margin-bottom: 0.8mm; }
.cta span { display: block; font-size: 10pt; }
.cta code { display: block; font-size: 8.6pt; color: #111; font-weight: bold; white-space: nowrap; margin-top: 0.4mm; }
footer { margin-top: 1mm; padding-top: 1mm; border-top: 1px solid #ccc; font-size: 6pt; color: #777; }
"""


def inline(s):
    codes = []
    s = re.sub(r"``\s?(.+?)\s?``|`([^`]+)`",
               lambda m: codes.append(m.group(1) or m.group(2)) or f"\0{len(codes)-1}\0", s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"==(.+?)==", r"<mark>\1</mark>", s)
    s = re.sub(r"\[\^(\d+)\]", r"<sup>\1</sup>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return re.sub("\0(\\d+)\0", lambda m: f"<code>{code(codes[int(m.group(1))])}</code>", s)


def code(c):
    c = html.escape(c)
    return re.sub(r"([/_|])", r"\1<wbr>", c) if len(c) > 19 else c


def cells(row):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def build(md):
    title, intro, footnotes, body = "", [], [], []
    state = {"panel": False, "sub": False, "lead": True}
    lines, i = md.splitlines(), 0

    def close(level):
        if state["sub"]:
            body.append("</div>"); state["sub"] = False
        if level == 2 and state["panel"]:
            body.append("</div></div>"); state["panel"] = False

    while i < len(lines):
        ln = lines[i]
        if ln.startswith("# "):
            title = inline(ln[2:])
        elif ln.strip() == "<!-- linkedin -->":  # LinkedIn-Box an dieser Stelle
            close(2)
            body.append(CTA)
        elif ln.strip() == "<!-- spalte -->":  # manueller Spaltenumbruch vor dem nächsten Kapitel
            state["brk"] = True
        elif ln.startswith("## "):
            close(2)
            state["n"] = state.get("n", 0) + 1
            cls = ""
            if state["n"] == 2:  # Einleitung unten in Spalte 1, CLI-Flags ab Spalte 2
                alt = html.escape(re.sub(r"`", "", " ".join(intro)), quote=True)
                body.append(f'<img class="term" src="Terminal%20Einstieg.png" alt="{alt}">')
                cls = " colbreak"
            if state.pop("brk", False):
                cls = " colbreak"
            state["h2"] = len(body)
            body.append(f'<div class="wrap{cls}"><div class="panel"><div class="sub"><h2>{LOGO}<span>{inline(re.sub(r"^\d+\.\s*", "", ln[3:]))}</span></h2>')
            state.update(panel=True, lead=True, sub=True, first=True)
        elif ln.startswith("### "):
            if state.pop("first", False):  # Kapitel mit Unterabschnitten: Titel + erster Abschnitt am Stück
                body[state["h2"]] = body[state["h2"]].replace('class="sub"', 'class="sub keep"')
            else:
                close(3)
                body.append('<div class="sub keep">')
            body.append(f'<h3>{inline(ln[4:])}</h3>')
            state.update(sub=True, lead=False)
        elif ln.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            body.append(f"<pre>{html.escape(chr(10).join(lines[i+1:j]))}</pre>")
            i = j
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(cells(lines[i])); i += 1
            head, rows = rows[0], rows[2:]  # rows[1] ist die Trennzeile
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            body.append(t + "</tbody></table>")
            state["lead"] = False  # Einleitung nur direkt unter dem Balken
            continue
        elif m := re.match(r"\[\^(\d+)\]:\s*(.*)", ln):
            footnotes.append(inline(m.group(2)))
        elif ln.strip():
            (intro if not state["panel"] else body).append(
                f'<p class="lead">{inline(ln)}</p>' if state["panel"] and state["lead"] else
                (inline(ln) if not state["panel"] else f"<p>{inline(ln)}</p>"))
            state["lead"] = False
        i += 1
    close(2)
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Claude Code Cheatsheet</title>'
            f'<style>{CSS}</style></head><body><header><div class="brand">{LOGO}<h1>{title}</h1><p>Die Kommandozeilen-Kurzreferenz</p></div><p class="legend"><mark>Hervorgehoben</mark>: meine meistgenutzten Befehle</p></header>'
            f'<div class="cols">{"".join(body)}</div><footer>{" ".join(footnotes)}</footer></body></html>')


if __name__ == "__main__":
    CSS = CSS.replace("CTA_TOP", "7.5mm")
    OUT_HTML.write_text(build(SRC.read_text()), encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()], check=True, capture_output=True)
    pages = len(re.findall(rb"/Type\s*/Page[^s]", OUT_PDF.read_bytes()))
    print(f"{OUT_PDF.name}: {pages} Seite(n)")
    sys.exit(0)
