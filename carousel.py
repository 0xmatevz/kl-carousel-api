"""
Knowledge Layer – Carousel Engine v4
- Every slide: full cyan (#A8EDEA) background
- All illustrations: black strokes/fills on cyan
- All text: black
- 50% top = illustration, 50% bottom = text
- Zero other colors
"""

import io
from reportlab.lib.pagesizes import inch
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit, ImageReader
import cairosvg
from PIL import Image

# ── Brand: 2 colors only ───────────────────────────────────────
BG   = "#A8EDEA"   # every slide background
INK  = "#181820"   # every stroke, fill, text

W = H = 9 * inch
ILLUS_Y  = H * 0.5
ILLUS_H  = H * 0.5
TEXT_TOP = H * 0.5
PAD      = 0.44 * inch

# ══════════════════════════════════════════════════════════════
#  SVG ILLUSTRATIONS  — cyan bg, black ink only
# ══════════════════════════════════════════════════════════════

def illus_cover():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <rect width="500" height="500" fill="{BG}"/>
  <circle cx="250" cy="250" r="175" fill="none" stroke="{INK}" stroke-width="1.5" opacity="0.15"/>
  <circle cx="250" cy="250" r="130" fill="none" stroke="{INK}" stroke-width="1.5" opacity="0.2"/>
  <polygon points="250,85 378,160 378,310 250,385 122,310 122,160"
    fill="none" stroke="{INK}" stroke-width="3"/>
  <g fill="{INK}">
    <circle cx="212" cy="208" r="7"/><circle cx="235" cy="208" r="7"/><circle cx="258" cy="208" r="7"/>
    <circle cx="212" cy="231" r="7"/><circle cx="235" cy="231" r="7"/><circle cx="258" cy="231" r="7"/><circle cx="281" cy="231" r="7"/>
    <circle cx="212" cy="254" r="7"/><circle cx="235" cy="254" r="7"/><circle cx="258" cy="254" r="7"/><circle cx="281" cy="254" r="7"/><circle cx="304" cy="254" r="7"/>
    <circle cx="212" cy="277" r="7"/><circle cx="235" cy="277" r="7"/><circle cx="258" cy="277" r="7"/>
    <circle cx="212" cy="300" r="7"/><circle cx="235" cy="300" r="7"/><circle cx="258" cy="300" r="7"/>
  </g>
  <circle cx="85"  cy="85"  r="5" fill="{INK}" opacity="0.25"/>
  <circle cx="415" cy="85"  r="5" fill="{INK}" opacity="0.25"/>
  <circle cx="85"  cy="415" r="5" fill="{INK}" opacity="0.25"/>
  <circle cx="415" cy="415" r="5" fill="{INK}" opacity="0.25"/>
  <circle cx="378" cy="160" r="8" fill="{INK}" opacity="0.5"/>
  <circle cx="122" cy="310" r="8" fill="{INK}" opacity="0.5"/>
</svg>"""

def illus_audit():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <rect width="500" height="500" fill="{BG}"/>
  <rect x="75" y="110" width="155" height="205" rx="14" fill="none" stroke="{INK}" stroke-width="3"/>
  <rect x="100" y="150" width="105" height="10" rx="5" fill="{INK}" opacity="0.3"/>
  <rect x="100" y="172" width="82"  height="10" rx="5" fill="{INK}" opacity="0.2"/>
  <rect x="100" y="194" width="92"  height="10" rx="5" fill="{INK}" opacity="0.2"/>
  <rect x="100" y="216" width="68"  height="10" rx="5" fill="{INK}" opacity="0.2"/>
  <circle cx="198" cy="290" r="28" fill="{INK}"/>
  <polyline points="184,290 195,303 216,277" fill="none" stroke="{BG}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="268" y="145" width="155" height="205" rx="14" fill="none" stroke="{INK}" stroke-width="2" opacity="0.35"/>
  <rect x="293" y="185" width="105" height="10" rx="5" fill="{INK}" opacity="0.15"/>
  <rect x="293" y="207" width="82"  height="10" rx="5" fill="{INK}" opacity="0.1"/>
  <rect x="293" y="229" width="92"  height="10" rx="5" fill="{INK}" opacity="0.1"/>
  <circle cx="392" cy="325" r="28" fill="none" stroke="{INK}" stroke-width="2.5" opacity="0.4"/>
  <polyline points="378,325 389,338 410,312" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.4"/>
  <rect x="220" y="78" width="46" height="36" rx="9" fill="{INK}" opacity="0.8"/>
  <path d="M230 78 V64 A13 13 0 0 1 256 64 V78" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity="0.8"/>
  <circle cx="243" cy="97" r="5" fill="{BG}" opacity="0.7"/>
</svg>"""

def illus_silos():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <rect width="500" height="500" fill="{BG}"/>
  <rect x="58" y="185" width="112" height="175" fill="none" stroke="{INK}" stroke-width="3"/>
  <ellipse cx="114" cy="185" rx="56" ry="18" fill="none" stroke="{INK}" stroke-width="3"/>
  <ellipse cx="114" cy="360" rx="56" ry="18" fill="none" stroke="{INK}" stroke-width="3"/>
  <text x="114" y="282" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="17">ERP</text>
  <rect x="194" y="145" width="112" height="215" fill="none" stroke="{INK}" stroke-width="2" opacity="0.5"/>
  <ellipse cx="250" cy="145" rx="56" ry="18" fill="none" stroke="{INK}" stroke-width="2" opacity="0.5"/>
  <ellipse cx="250" cy="360" rx="56" ry="18" fill="none" stroke="{INK}" stroke-width="2" opacity="0.5"/>
  <text x="250" y="262" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="17" opacity="0.5">QMS</text>
  <rect x="330" y="185" width="112" height="175" fill="none" stroke="{INK}" stroke-width="2" opacity="0.25"/>
  <ellipse cx="386" cy="185" rx="56" ry="18" fill="none" stroke="{INK}" stroke-width="2" opacity="0.25"/>
  <ellipse cx="386" cy="360" rx="56" ry="18" fill="none" stroke="{INK}" stroke-width="2" opacity="0.25"/>
  <text x="386" y="282" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="17" opacity="0.25">CRM</text>
  <line x1="172" y1="262" x2="192" y2="242" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>
  <line x1="192" y1="262" x2="172" y2="242" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity="0.6"/>
  <line x1="308" y1="262" x2="328" y2="242" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity="0.35"/>
  <line x1="328" y1="262" x2="308" y2="242" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity="0.35"/>
</svg>"""

def illus_procurement():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <rect width="500" height="500" fill="{BG}"/>
  <rect x="38" y="208" width="145" height="98" rx="10" fill="none" stroke="{INK}" stroke-width="2" opacity="0.25"/>
  <rect x="50" y="192" width="145" height="98" rx="10" fill="none" stroke="{INK}" stroke-width="2" opacity="0.45"/>
  <rect x="62" y="176" width="145" height="98" rx="10" fill="none" stroke="{INK}" stroke-width="3"/>
  <polyline points="62,176 134,228 207,176" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
  <text x="134" y="316" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="14" opacity="0.6">21 DAYS</text>
  <line x1="228" y1="252" x2="292" y2="252" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity="0.5"/>
  <polygon points="287,242 304,252 287,262" fill="{INK}" opacity="0.5"/>
  <circle cx="382" cy="224" r="72" fill="none" stroke="{INK}" stroke-width="3"/>
  <polyline points="340,224 370,254 424,194" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="382" y="340" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="14" opacity="0.6">HOURS</text>
</svg>"""

def illus_timeline():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <rect width="500" height="500" fill="{BG}"/>
  <line x1="250" y1="75" x2="250" y2="425" stroke="{INK}" stroke-width="2" opacity="0.2"/>
  <circle cx="250" cy="130" r="32" fill="{INK}"/>
  <polyline points="234,130 246,143 268,117" fill="none" stroke="{BG}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="300" y="120" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="17">IQ</text>
  <text x="300" y="142" fill="{INK}" font-family="Helvetica" font-size="13" opacity="0.5">Installation</text>
  <text x="170" y="135" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-size="12" opacity="0.4">Wk 1</text>
  <circle cx="250" cy="255" r="32" fill="{INK}" opacity="0.55"/>
  <polyline points="234,255 246,268 268,242" fill="none" stroke="{BG}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="300" y="245" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="17" opacity="0.6">OQ</text>
  <text x="300" y="267" fill="{INK}" font-family="Helvetica" font-size="13" opacity="0.4">Operational</text>
  <text x="170" y="260" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-size="12" opacity="0.4">Wk 4</text>
  <circle cx="250" cy="378" r="32" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="8,6" opacity="0.35"/>
  <text x="300" y="368" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="17" opacity="0.35">PQ</text>
  <text x="300" y="390" fill="{INK}" font-family="Helvetica" font-size="13" opacity="0.25">Performance</text>
  <text x="170" y="383" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-size="12" opacity="0.3">Wk 12</text>
</svg>"""

def illus_nodes():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <rect width="500" height="500" fill="{BG}"/>
  <g stroke="{INK}" stroke-width="2" opacity="0.25">
    <line x1="250" y1="250" x2="128" y2="128"/>
    <line x1="250" y1="250" x2="372" y2="128"/>
    <line x1="250" y1="250" x2="98"  y2="318"/>
    <line x1="250" y1="250" x2="402" y2="318"/>
    <line x1="250" y1="250" x2="250" y2="418"/>
  </g>
  <circle cx="128" cy="128" r="30" fill="none" stroke="{INK}" stroke-width="2" opacity="0.5"/>
  <text x="128" y="133" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="12" opacity="0.6">ERP</text>
  <circle cx="372" cy="128" r="30" fill="none" stroke="{INK}" stroke-width="2" opacity="0.5"/>
  <text x="372" y="133" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="12" opacity="0.6">QMS</text>
  <circle cx="98"  cy="318" r="30" fill="none" stroke="{INK}" stroke-width="2" opacity="0.3"/>
  <text x="98"  y="323" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="12" opacity="0.35">CRM</text>
  <circle cx="402" cy="318" r="30" fill="none" stroke="{INK}" stroke-width="2" opacity="0.3"/>
  <text x="402" y="323" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="12" opacity="0.35">LMS</text>
  <circle cx="250" cy="418" r="30" fill="none" stroke="{INK}" stroke-width="2" opacity="0.3"/>
  <text x="250" y="423" text-anchor="middle" fill="{INK}" font-family="Helvetica" font-weight="bold" font-size="12" opacity="0.35">SCM</text>
  <circle cx="250" cy="250" r="55" fill="{INK}"/>
  <text x="250" y="244" text-anchor="middle" fill="{BG}" font-family="Helvetica" font-weight="bold" font-size="13">Knowledge</text>
  <text x="250" y="263" text-anchor="middle" fill="{BG}" font-family="Helvetica" font-weight="bold" font-size="13">Layer</text>
</svg>"""

def illus_chart():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 260">
  <rect width="500" height="260" fill="{BG}"/>
  <rect x="38"  y="210" width="52" height="30"  rx="6" fill="{INK}" opacity="0.15"/>
  <rect x="108" y="178" width="52" height="62"  rx="6" fill="{INK}" opacity="0.28"/>
  <rect x="178" y="138" width="52" height="102" rx="6" fill="{INK}" opacity="0.44"/>
  <rect x="248" y="90"  width="52" height="150" rx="6" fill="{INK}" opacity="0.62"/>
  <rect x="318" y="38"  width="52" height="202" rx="6" fill="{INK}" opacity="0.85"/>
  <polyline points="64,212 134,180 204,140 274,92 344,40"
    fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>
  <circle cx="344" cy="40" r="7" fill="{INK}" opacity="0.9"/>
  <g fill="{INK}" opacity="0.15">
    <circle cx="418" cy="36" r="4"/><circle cx="438" cy="36" r="4"/><circle cx="458" cy="36" r="4"/>
    <circle cx="418" cy="56" r="4"/><circle cx="438" cy="56" r="4"/><circle cx="458" cy="56" r="4"/>
    <circle cx="418" cy="76" r="4"/><circle cx="438" cy="76" r="4"/><circle cx="458" cy="76" r="4"/>
  </g>
</svg>"""

ILLUSTRATIONS = {
    "cover":    illus_cover,
    "audit":    illus_audit,
    "silos":    illus_silos,
    "email":    illus_procurement,
    "timeline": illus_timeline,
    "nodes":    illus_nodes,
    "chart":    illus_chart,
}

SIGNAL_ILLUSTRATIONS = ["audit", "silos", "email", "timeline", "nodes", "audit", "silos"]

def get_illus_key(index):
    return SIGNAL_ILLUSTRATIONS[index % len(SIGNAL_ILLUSTRATIONS)]

# ══════════════════════════════════════════════════════════════
#  RENDER HELPERS
# ══════════════════════════════════════════════════════════════

def svg_to_reader(svg_str, w_px, h_px):
    png = cairosvg.svg2png(bytestring=svg_str.encode(), output_width=w_px, output_height=h_px)
    img = Image.open(io.BytesIO(png)).convert("RGBA")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return ImageReader(buf)

def tw(text, font, size, max_w, c):
    return simpleSplit(text, font, size, max_w)

def draw_full_bg(c):
    c.setFillColor(HexColor(BG))
    c.rect(0, 0, W, H, fill=1, stroke=0)

def draw_illus(c, svg_key, chart=False):
    svg_str = ILLUSTRATIONS[svg_key]()
    vb_h = 260 if chart else 500
    px = int(W * 2)
    py = int(ILLUS_H * 2 * vb_h / 500)
    reader = svg_to_reader(svg_str, px, py)
    ih = ILLUS_H * vb_h / 500
    c.drawImage(reader, 0, ILLUS_Y + (ILLUS_H - ih) / 2, width=W, height=ih, mask='auto')

def draw_divider(c):
    c.setFillColor(HexColor(INK))
    c.rect(PAD, ILLUS_Y - 0.005 * inch, W - PAD * 2, 0.020 * inch, fill=1, stroke=0)

def draw_logo(c):
    bs = 0.38 * inch
    bx, by = 0.34 * inch, H - bs - 0.28 * inch
    c.setFillColor(HexColor(INK))
    c.roundRect(bx, by, bs, bs, radius=bs * 0.15, fill=1, stroke=0)
    c.setFillColor(HexColor(BG))
    dr, ds = 1.6, 5.2
    for col in range(3):
        for row in range(3):
            c.circle(bx + bs * 0.18 + col * ds, by + bs * 0.18 + row * ds, dr, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 0.09 * inch)
    c.drawRightString(bx + bs - 0.04 * inch, by + 0.05 * inch, "AI")
    c.setFillColor(HexColor(INK))
    c.setFont("Helvetica-Bold", 0.17 * inch)
    c.drawString(bx + bs + 0.14 * inch, by + bs * 0.28, "Knowledge Layer")

def draw_counter(c, n, total):
    c.setFillColor(HexColor(INK))
    c.setFont("Helvetica", 0.13 * inch)
    c.drawRightString(W - PAD, 0.22 * inch, f"{n} / {total}")

def draw_text_block(c, tag, heading, body_lines):
    INK_C = HexColor(INK)
    y = TEXT_TOP - 0.44 * inch
    if tag:
        c.setFillColor(INK_C)
        c.setFont("Helvetica-Bold", 0.13 * inch)
        c.drawString(PAD, y, tag.upper())
        y -= 0.30 * inch
    c.setFillColor(INK_C)
    c.setFont("Helvetica-Bold", 0.35 * inch)
    for line in tw(heading, "Helvetica-Bold", 0.35 * inch, W - PAD * 2, c)[:2]:
        c.drawString(PAD, y, line)
        y -= 0.42 * inch
    c.setFillColor(INK_C)
    c.rect(PAD, y + 0.08 * inch, W - PAD * 2, 0.016 * inch, fill=1, stroke=0)
    y -= 0.22 * inch
    for item in body_lines[:3]:
        c.setFillColor(INK_C)
        c.circle(PAD + 0.10 * inch, y + 0.08 * inch, 0.030 * inch, fill=1, stroke=0)
        c.setFont("Helvetica", 0.175 * inch)
        for wl in tw(item, "Helvetica", 0.175 * inch, W - PAD * 2 - 0.28 * inch, c)[:2]:
            c.drawString(PAD + 0.26 * inch, y, wl)
            y -= 0.225 * inch
        y -= 0.04 * inch
        if y < 0.36 * inch:
            break

# ══════════════════════════════════════════════════════════════
#  SLIDE RENDERERS
# ══════════════════════════════════════════════════════════════

def render_cover(c, topic, subtitle, total):
    draw_full_bg(c)
    draw_illus(c, "cover")
    draw_divider(c)
    draw_logo(c)
    INK_C = HexColor(INK)
    y = TEXT_TOP - 0.46 * inch
    c.setFillColor(INK_C)
    c.setFont("Helvetica-Bold", 0.38 * inch)
    for line in tw(topic, "Helvetica-Bold", 0.38 * inch, W - PAD * 2, c)[:3]:
        c.drawString(PAD, y, line)
        y -= 0.45 * inch
    c.setFont("Helvetica", 0.175 * inch)
    for line in tw(subtitle, "Helvetica", 0.175 * inch, W - PAD * 2, c)[:2]:
        c.drawString(PAD, y, line)
        y -= 0.23 * inch
    draw_counter(c, 1, total)

def render_content(c, heading, body_lines, tag, illus_key, n, total):
    draw_full_bg(c)
    draw_illus(c, illus_key)
    draw_divider(c)
    draw_logo(c)
    draw_text_block(c, tag, heading, body_lines)
    draw_counter(c, n, total)

def render_cta(c, heading, body, website, n, total):
    draw_full_bg(c)
    draw_illus(c, "chart", chart=True)
    draw_divider(c)
    draw_logo(c)
    INK_C = HexColor(INK)
    y = TEXT_TOP - 0.46 * inch
    c.setFillColor(INK_C)
    c.setFont("Helvetica-Bold", 0.38 * inch)
    for line in tw(heading, "Helvetica-Bold", 0.38 * inch, W - PAD * 2, c)[:2]:
        c.drawString(PAD, y, line)
        y -= 0.45 * inch
    c.setFont("Helvetica", 0.175 * inch)
    for line in tw(body, "Helvetica", 0.175 * inch, W - PAD * 2, c)[:3]:
        c.drawString(PAD, y, line)
        y -= 0.225 * inch
    pill_w, pill_h = 2.7 * inch, 0.40 * inch
    c.setFillColor(INK_C)
    c.roundRect(PAD, 0.20 * inch, pill_w, pill_h, radius=pill_h / 2, fill=1, stroke=0)
    c.setFillColor(HexColor(BG))
    c.setFont("Helvetica-Bold", 0.16 * inch)
    c.drawCentredString(PAD + pill_w / 2, 0.38 * inch, f"\u2192  {website}")
    draw_counter(c, n, total)

# ══════════════════════════════════════════════════════════════
#  PUBLIC API
# ══════════════════════════════════════════════════════════════

def generate_carousel_bytes(topic, subtitle, signals, cta):
    buf = io.BytesIO()
    total = len(signals) + 2
    c = canvas.Canvas(buf, pagesize=(W, H))

    render_cover(c, topic, subtitle, total)
    c.showPage()

    for i, signal in enumerate(signals):
        render_content(
            c,
            heading=signal.get("heading", ""),
            body_lines=signal.get("bullets", []),
            tag=f"Signal {i+1:02d}",
            illus_key=get_illus_key(i),
            n=i + 2,
            total=total
        )
        c.showPage()

    render_cta(
        c,
        heading=cta.get("heading", "Ready to get started?"),
        body=cta.get("body", ""),
        website=cta.get("website", "knowledgelayer.ai"),
        n=total,
        total=total
    )
    c.showPage()

    c.save()
    buf.seek(0)
    return buf.read()
