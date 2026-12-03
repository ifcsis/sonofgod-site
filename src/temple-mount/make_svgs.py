#!/usr/bin/env python3
"""Draw the diagrams for 'The Temple Mount in the Time of Jesus' as inline SVG files.

All geometry is simplified and approximate; the captions on the page say so.
Run from the repository root:  python3 src/temple-mount/make_svgs.py
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "svg")
os.makedirs(OUT, exist_ok=True)

INK, SOFT, FAINT, RULE = "#182029", "#4A5A61", "#7C8A8E", "#BFC7BF"
VERD, GOLD, WASH, SURF, TERRA, SAND = "#2E6E60", "#9A6E1F", "#EFE2C4", "#F3F5F2", "#A85F35", "#DDBB7A"
FONT = "font-family=\"Georgia,serif\""
MONO = "font-family=\"ui-monospace,Menlo,monospace\""


def save(name, body, w, h, title, desc):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
           f'aria-labelledby="{name}-t {name}-d" class="diagram">'
           f'<title id="{name}-t">{title}</title><desc id="{name}-d">{desc}</desc>{body}</svg>')
    open(os.path.join(OUT, name + ".svg"), "w").write(svg)


def t(x, y, s, size=12, fill=INK, anchor="start", mono=False, weight=400, italic=False, rotate=None):
    f = MONO if mono else FONT
    r = f' transform="rotate({rotate} {x} {y})"' if rotate is not None else ""
    it = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {f}{it}{r}>{s}</text>')


# ------------------------------------------------------------------ 1. plan of the platform
# metres, origin at the south-west corner, north up. Simplified trapezoid:
# west 485 m, south 281 m, east ~466 m, north ~315 m.
S, OX, OY = 1.18, 150, 640            # px per metre, svg x of SW corner, svg y of SW corner
P = lambda x, y: (OX + x * S, OY - y * S)
def poly(pts, **kw):
    a = " ".join("%.1f,%.1f" % P(*p) for p in pts)
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<polygon points="{a}" {attrs}/>'
def rect(x0, y0, x1, y1, **kw):
    return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)

SW, SE, NE, NW = (0, 0), (281, 0), (310, 466), (-5, 485)
b = []
b.append(f'<rect width="760" height="760" fill="{SURF}"/>')
# platform
b.append(poly([SW, SE, NE, NW], fill=WASH, stroke=INK, stroke_width=2.2))
# porticoes (west, north, east ~15 m deep) and Royal Stoa (south, ~33 m)
b.append(poly([(0, 33), (15, 33), (13, 470), (-4, 470)], fill=SAND, stroke="none", opacity=".75"))
b.append(poly([(-4, 470), (307, 452), (310, 466), (-5, 485)], fill=SAND, stroke="none", opacity=".75"))
b.append(poly([(266, 0), (281, 0), (310, 466), (295, 452)], fill=SAND, stroke="none", opacity=".75"))
b.append(rect(0, 0, 281, 33, fill=TERRA, opacity=".85"))
# inner sacred enclosure (raised platform) with soreg
b.append(rect(62, 258, 262, 352, fill="none", stroke=VERD, stroke_width=1.6, stroke_dasharray="5 4"))
b.append(rect(80, 270, 250, 340, fill="#E4E8E4", stroke=INK, stroke_width=1.4))
b.append(rect(184, 270, 250, 340, fill="#D9DED8", stroke=INK, stroke_width=1))          # court of women
b.append(rect(96, 287, 136, 323, fill=GOLD, stroke=INK, stroke_width=1))                # sanctuary
b.append(rect(150, 298, 166, 312, fill="#8C8C84", stroke=INK, stroke_width=.8))          # altar
# Antonia fortress, north-west
b.append(rect(-12, 478, 112, 528, fill="#C9CCC4", stroke=INK, stroke_width=1.6))
for cx, cy in [(-12, 478), (112, 478), (112, 528), (-12, 528)]:
    b.append(rect(cx - 7, cy - 7, cx + 7, cy + 7, fill="#B5B9B0", stroke=INK, stroke_width=1))
# football field to scale (109.7 x 48.8 m incl. end zones)
b.append(rect(150, 70, 259.7, 118.8, fill="none", stroke=VERD, stroke_width=1.3))
for k in range(1, 12):
    x = 150 + 9.14 + (91.44 / 10) * (k - 1)
    if x < 259.7 - 9:
        b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width=".5"/>' % (*P(x, 70), *P(x, 118.8), VERD))
x, y = P(204.85, 94.4)
b.append(t(x, y + 4, "football field, to scale", 10.5, VERD, "middle", italic=True))

# gates and approaches
def gate(x, y, label, lx, ly, anchor="start"):
    gx, gy = P(x, y)
    b.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4.2" fill="{VERD}" stroke="#fff" stroke-width="1.2"/>')
    b.append(f'<line x1="{gx:.1f}" y1="{gy:.1f}" x2="{lx}" y2="{ly - 4}" stroke="{FAINT}" stroke-width=".7"/>')
    b.append(t(lx, ly, label, 11.5, INK, anchor))
def wgate(y, label):
    gx, gy = P(-2 if y > 150 else 0, y)
    b.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4.2" fill="{VERD}" stroke="#fff" stroke-width="1.2"/>')
    b.append(f'<line x1="{gx-6:.1f}" y1="{gy:.1f}" x2="{gx-14:.1f}" y2="{gy:.1f}" stroke="{FAINT}" stroke-width=".8"/>')
    b.append(t(gx - 18, gy + 4, label, 11.5, INK, "end"))
gate(95, 0, "Double Gate (Huldah)", 220, 676, "middle")
gate(190, 0, "Triple Gate (Huldah)", 395, 676, "middle")
wgate(12, "Robinson's Arch")
b.append(t(P(0,12)[0]-18, P(0,12)[1]+18, "and stairway", 10.5, SOFT, "end"))
wgate(90, "Barclay's Gate")
wgate(180, "Wilson's Arch (bridge)")
wgate(235, "Warren's Gate")
gate(300, 320, "Eastern (Shushan) Gate", 535, 268)
gx, gy = P(180, 459)
b.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4.2" fill="{VERD}" stroke="#fff" stroke-width="1.2"/>')
b.append(t(gx, gy + 20, "Tadi Gate", 11.5, INK, "middle"))

# labels
lx, ly = P(140.5, 16); b.append(t(lx, ly + 4, "ROYAL STOA", 11, "#fff", "middle", mono=True, weight=600))
lx, ly = P(140.5, 200); b.append(t(lx, ly, "OUTER COURT", 13, SOFT, "middle", mono=True, weight=600))
b.append(t(lx, ly + 16, "open to all; the Mishnah calls the precinct", 11, SOFT, "middle", italic=True))
b.append(t(lx, ly + 30, "“the Mountain of the House”", 11, SOFT, "middle", italic=True))
lx, ly = P(116, 305); b.append(t(lx, ly + 4, "Sanctuary", 10, INK, "middle"))
lx, ly = P(217, 305); b.append(t(lx, ly + 4, "Court of", 9.5, INK, "middle")); b.append(t(lx, ly + 15, "the Women", 9.5, INK, "middle"))
lx, ly = P(162, 352); b.append(t(lx, ly - 5, "soreg (balustrade)", 10, VERD, "middle", italic=True))
lx, ly = P(50, 503); b.append(t(lx, ly + 4, "ANTONIA FORTRESS", 10.5, INK, "middle", mono=True, weight=600))
lx, ly = P(303, 230); b.append(t(lx + 16, ly, "Solomon’s Porch", 11.5, INK, "start", italic=True))
b.append(t(lx + 16, ly + 14, "(eastern portico)", 10.5, SOFT, "start"))
# wall lengths
x0, y0 = P(8, 330); b.append(t(x0 + 4, y0, "Western wall ≈ 488 m", 10.5, SOFT, "middle", mono=True, rotate=-90))
x0, y0 = P(140, 0); b.append(t(x0, y0 + 62, "Southern wall ≈ 281 m", 11, SOFT, "middle", mono=True))
x0, y0 = P(230, 472); b.append(t(x0, y0 - 14, "Northern wall ≈ 315 m", 11, SOFT, "middle", mono=True))
x0, y0 = P(296, 120); b.append(t(x0 + 30, y0, "Eastern wall ≈ 466–470 m", 11, SOFT, "middle", mono=True, rotate=-87))
# north arrow and scale bar
b.append(f'<g transform="translate(690,80)"><path d="M0,-26 L9,8 L0,2 L-9,8 Z" fill="{INK}"/>' + t(0, 26, "N", 13, INK, "middle", weight=600) + '</g>')
x0, y0 = 560, 735
b.append(f'<rect x="{x0}" y="{y0}" width="{100*S:.1f}" height="6" fill="{INK}"/><rect x="{x0}" y="{y0}" width="{50*S:.1f}" height="6" fill="#fff" stroke="{INK}"/>')
b.append(t(x0, y0 - 6, "0", 10, SOFT, "middle", mono=True)); b.append(t(x0 + 100 * S, y0 - 6, "100 m", 10, SOFT, "middle", mono=True))
# legend
lg = 590
b.append(f'<rect x="{lg-12}" y="560" width="178" height="96" fill="#fff" stroke="{RULE}"/>')
for i, (c, s) in enumerate([(TERRA, "Royal Stoa"), (SAND, "porticoes (colonnades)"), (GOLD, "sanctuary"), ("#D9DED8", "inner courts (raised)")]):
    b.append(f'<rect x="{lg}" y="{572+i*20}" width="14" height="11" fill="{c}" stroke="{INK}" stroke-width=".5"/>')
    b.append(t(lg + 22, 582 + i * 20, s, 11))
save("plan", "".join(b), 760, 760, "Plan of the Herodian Temple Mount",
     "Simplified plan, north up: the trapezoidal platform with the Royal Stoa on the south, porticoes on the other three "
     "sides, the raised inner courts and sanctuary inside the balustrade, the Antonia Fortress at the north-west corner, "
     "the gates, and an American football field drawn to the same scale.")

# ------------------------------------------------------------------ 2. inner courts (Mishnah Middot)
C, X0, Y0 = 2.05, 50, 70           # px per cubit; west edge x; north edge y. East is to the right.
Q = lambda x, y: (X0 + x * C, Y0 + y * C)
def r2(x0, y0, x1, y1, **kw):
    (a, b_), (c, d) = Q(x0, y0), Q(x1, y1)
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<rect x="{a:.1f}" y="{b_:.1f}" width="{c-a:.1f}" height="{d-b_:.1f}" {attrs}/>'
b = [f'<rect width="900" height="470" fill="{SURF}"/>']
b.append(r2(-12, -12, 334, 147, fill="none", stroke=VERD, stroke_width=1.5, stroke_dasharray="5 4"))   # soreg
b.append(r2(-6, -6, 328, 141, fill="#E8EBE6", stroke=RULE))                                          # hel terrace
b.append(r2(0, 0, 187, 135, fill="#E4E8E4", stroke=INK, stroke_width=1.6))                           # azarah
b.append(r2(187, 0, 322, 135, fill="#D9DED8", stroke=INK, stroke_width=1.6))                         # women
for (x0, y0) in [(187, 0), (282, 0), (187, 95), (282, 95)]:
    b.append(r2(x0, y0, x0 + 40, y0 + 40, fill="#C9CCC4", stroke=INK, stroke_width=.8))
# sanctuary: body 11..89 (70 wide), porch 89..111 (100 wide)
b.append(r2(11, 32.5, 89, 102.5, fill=GOLD, stroke=INK, stroke_width=1.2))
b.append(r2(89, 17.5, 111, 117.5, fill="#B98A3A", stroke=INK, stroke_width=1.2))
b.append(r2(17, 42.5, 37, 92.5, fill="#7A5517", stroke=INK, stroke_width=.8))
x, y = Q(37, 42.5); x2, y2 = Q(37, 92.5)
b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="2.2" stroke-dasharray="3 2"/>')
b.append(r2(133, 51.5, 165, 83.5, fill="#8C8C84", stroke=INK, stroke_width=1))                       # altar
b.append(r2(118, 84, 124, 90, fill=VERD, stroke=INK, stroke_width=.6))                               # laver
b.append(r2(176, 0, 187, 135, fill="none", stroke=INK, stroke_width=.6, stroke_dasharray="2 2"))     # court of Israel strip
# Nicanor gate
x, y = Q(187, 67.5)
b.append(f'<path d="M{x:.1f},{y-26:.1f} A26,26 0 0,1 {x:.1f},{y+26:.1f}" fill="none" stroke="{TERRA}" stroke-width="3"/>')
x, y = Q(322, 67.5)
b.append(f'<rect x="{x-3:.1f}" y="{y-12:.1f}" width="6" height="24" fill="{TERRA}"/>')
# labels
def lab(cx, cy, lines, size=11, fill=INK, mono=False):
    x, y = Q(cx, cy)
    for i, s in enumerate(lines):
        b.append(t(x, y + i * (size + 3), s, size, fill, "middle", mono=mono))
lab(27, 64, ["Holy of", "Holies"], 10.5, "#fff")
lab(57, 66, ["Holy Place"], 11, INK)
lab(100, 64, ["Porch"], 10.5, INK)
lab(149, 66, ["Altar"], 10.5, "#fff")
lab(150, 110, ["Court of the Priests"], 11)
lab(150, 15, ["place of slaughter (north side)"], 10.5, SOFT)
lab(181.5, 120, ["Israel"], 9, SOFT)
lab(254, 62, ["Court of the Women"], 12)
lab(254, 76, ["treasury chests (Mark 12:41)"], 10, SOFT)
lab(207, 22, ["Nazirites"], 9, SOFT); lab(302, 22, ["Wood"], 9, SOFT)
lab(207, 117, ["Lepers"], 9, SOFT); lab(302, 117, ["Oils"], 9, SOFT)
x, y = Q(187, 67.5); b.append(t(x - 6, y + 42, "Nicanor Gate", 11, TERRA, "end"))
b.append(t(x - 6, y + 55, "15 curved steps", 10, SOFT, "end"))
x, y = Q(322, 67.5); x += 36; b.append(t(x, y - 16, "East gate", 11, TERRA)); b.append(t(x, y - 3, "(often called", 10, SOFT)); b.append(t(x, y + 10, "the “Beautiful”", 10, SOFT)); b.append(t(x, y + 23, "gate; debated)", 10, SOFT))
x, y = Q(37, 92.5); b.append(t(x + 4, y + 30, "veil (Matt 27:51)", 10, SOFT, "start", italic=True))
x, y = Q(118, 90); b.append(t(x - 2, y + 18, "laver", 10, SOFT, "end"))
x, y = Q(160, -12); b.append(t(x, y - 6, "soreg (balustrade) with warning inscriptions", 11, VERD, "middle", italic=True))
x, y = Q(160, 147); b.append(t(x, y + 18, "WEST  ←", 10, SOFT, "end", mono=True)); b.append(t(x + 20, y + 18, "→  EAST (toward the Mount of Olives)", 10, SOFT, "start", mono=True))
# scale
x0, y0 = 600, 455
b.append(f'<rect x="{x0}" y="{y0-6}" width="{50*C:.1f}" height="5" fill="{INK}"/>')
b.append(t(x0, y0 - 10, "0", 9.5, SOFT, "middle", mono=True)); b.append(t(x0 + 50 * C, y0 - 10, "50 cubits (≈ 23–26 m)", 9.5, SOFT, "middle", mono=True))
save("courts", "".join(b), 900, 470, "Plan of the inner courts and sanctuary",
     "Schematic plan, east to the right, following the measurements of Mishnah Middot: the Court of the Women with its four "
     "corner chambers, the Nicanor Gate, the narrow Court of Israel, the Court of the Priests with the altar and laver, and "
     "the sanctuary with its porch, Holy Place and Holy of Holies, all inside the balustrade.")

# ------------------------------------------------------------------ 3. size comparison (acres)
rows = [("American football field (with end zones)", 1.32, SOFT),
        ("Herodian Temple Mount platform", 35.6, GOLD),
        ("National Mall core, Capitol to 14th Street", 81, VERD),
        ("National Mall, Grant Memorial to Lincoln Memorial", 309.2, VERD)]
b = [f'<rect width="760" height="250" fill="{SURF}"/>']
mx, L = 400.0, 400
for i, (lbl, v, c) in enumerate(rows):
    y = 40 + i * 50
    b.append(t(20, y + 17, lbl, 12.5))
    w = max(2, v / mx * L)
    b.append(f'<rect x="330" y="{y+3}" width="{w:.1f}" height="20" fill="{c}"/>')
    b.append(t(336 + w, y + 18, f"{v:g} acres", 11.5, INK, mono=True))
b.append(t(20, 238, "One acre = 43,560 sq ft. Temple Mount ≈ 144,000 m² ≈ 1.55 million sq ft.", 10.5, SOFT, italic=True))
save("sizes", "".join(b), 760, 250, "Area comparison in acres",
     "Bar chart: a football field is 1.3 acres; the Temple Mount platform about 35.6 acres; the core of the National Mall "
     "between the Capitol and 14th Street about 81 acres; the Mall from the Grant Memorial to the Lincoln Memorial 309 acres.")

# ------------------------------------------------------------------ 4. capacity comparison (people)
rows = [("Outer court, standing space (5 sq ft each)", (210000, 232500), GOLD),
        ("Outer court, concentrated assembly (7 sq ft)", (150000, 166000), GOLD),
        ("Narendra Modi Stadium, India (largest stadium)", (132000,), SOFT),
        ("Michigan Stadium (largest in the U.S.)", (107601,), SOFT),
        ("Outer court, unconcentrated assembly (15 sq ft)", (70000, 77500), SAND)]
b = [f'<rect width="760" height="300" fill="{SURF}"/>']
mx, L = 240000, 260
for i, (lbl, v, c) in enumerate(rows):
    y = 30 + i * 50
    b.append(t(20, y + 17, lbl, 12))
    w = v[0] / mx * L
    b.append(f'<rect x="355" y="{y+3}" width="{w:.1f}" height="20" fill="{c}"/>')
    if len(v) > 1:
        w2 = v[1] / mx * L
        b.append(f'<rect x="{355+w:.1f}" y="{y+3}" width="{w2-w:.1f}" height="20" fill="{c}" opacity=".45"/>')
        w = w2
    b.append(t(361 + w, y + 18, "–".join(f"{n:,}" for n in v), 11.5, INK, mono=True))
b.append(t(20, 288, "Open outer court taken as 1.05–1.16 million sq ft (about 68–75% of the platform); factors from IBC Table 1004.5.", 10.5, SOFT, italic=True))
save("capacity", "".join(b), 760, 300, "Crowd capacity of the outer court compared with the largest stadiums",
     "Bar chart: by modern building-code occupant-load factors the open outer court would hold about 210,000 to 232,000 people standing, "
     "150,000 to 166,000 at concentrated-assembly density, or 70,000 to 77,500 at table density; the largest stadium in the world seats 132,000 and the "
     "largest in the United States 107,601.")

print("wrote", sorted(os.listdir(OUT)))
