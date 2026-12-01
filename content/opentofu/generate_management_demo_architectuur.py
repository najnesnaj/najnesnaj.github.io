#!/usr/bin/env python3
"""Genereert de managementdemo-presentatie (16:9) met python-pptx.

Gebruik:
    python3 generate_management_demo_architectuur.py            # alleen .pptx
    python3 generate_management_demo_architectuur.py --export   # ook PDF + genummerde PNG's

De export gebruikt libreoffice --headless --convert-to pdf en
pdftoppm -png -r 150 (uitvoer in slides_png/).
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Inches, Pt

# ---------------------------------------------------------------------------
# Stijl
# ---------------------------------------------------------------------------
BG = RGBColor(0xF8, 0xFA, 0xFC)
DARK = RGBColor(0x0F, 0x17, 0x2A)
BLUE = RGBColor(0x25, 0x63, 0xEB)
TEAL = RGBColor(0x0D, 0x94, 0x88)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED = RGBColor(0x47, 0x55, 0x69)
FAINT = RGBColor(0xE2, 0xE8, 0xF0)
PALE_BLUE = RGBColor(0xEF, 0xF6, 0xFF)
FOOTER = RGBColor(0x94, 0xA3, 0xB8)
SUBTITLE_DARK = RGBColor(0xCB, 0xD5, 0xE1)

FONT = "Arial"
SLIDE_W = 13.333
SLIDE_H = 7.5
MARGIN = 0.78
CONTENT_W = SLIDE_W - 2 * MARGIN

HERE = Path(__file__).resolve().parent
PPTX_NAME = "management_demo_architectuur.pptx"
PDF_NAME = "management_demo_architectuur.pdf"
PNG_DIR = "slides_png"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def add_text(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    lines: str | list[str],
    size: float = 20,
    color: RGBColor = DARK,
    bold: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    anchor: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.12,
    margin: float = 0.0,
):
    """Voegt een tekstvak toe; elke regel wordt een eigen alinea."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0)
    tf.vertical_anchor = anchor

    if isinstance(lines, str):
        lines = [lines]
    for i, text in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        run = p.add_run()
        run.text = text
        run.font.name = FONT
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return box


def add_rect(
    slide,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: RGBColor,
    line: RGBColor | None = None,
    line_width: float = 1.0,
    rounded: bool = False,
):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(
        shape_type, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    if rounded:
        shape.adjustments[0] = 0.07
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(line_width)
    return shape


def add_card(slide, x: float, y: float, w: float, h: float, accent: RGBColor):
    """Witte kaart met dunne rand en een subtiele accentstreep bovenaan."""
    add_rect(slide, x, y, w, h, WHITE, FAINT, 1.0, rounded=True)
    add_rect(slide, x + 0.28, y + 0.16, w - 0.56, 0.065, accent)
    return x, y, w, h


def add_badge(slide, x: float, y: float, text: str, accent: RGBColor, size=0.62):
    add_rect(slide, x, y, size, size, accent, rounded=True)
    add_text(
        slide,
        x,
        y,
        size,
        size,
        text,
        size=21,
        color=WHITE,
        bold=True,
        align=PP_ALIGN.CENTER,
        anchor=MSO_ANCHOR.MIDDLE,
    )


def add_arrow(slide, x: float, y: float, w: float, h: float, color: RGBColor = BLUE):
    arrow = slide.shapes.add_shape(
        MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    arrow.adjustments[0] = 0.42
    arrow.adjustments[1] = 0.55
    arrow.fill.solid()
    arrow.fill.fore_color.rgb = color
    arrow.line.fill.background()
    return arrow


def add_divider(slide, x: float, y: float, w: float, color: RGBColor = FAINT):
    add_rect(slide, x, y, w, 0.02, color)


def new_slide(prs: Presentation, dark: bool = False):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = DARK if dark else BG
    return slide


def add_slide_title(slide, title: str, number: int):
    add_text(slide, MARGIN, 0.50, CONTENT_W, 0.72, title, 34, DARK, True)
    add_rect(slide, MARGIN, 1.30, 1.15, 0.065, BLUE)
    add_rect(slide, MARGIN + 1.25, 1.32, CONTENT_W - 1.25, 0.025, FAINT)
    # Subtiele dianummering voor het monteren in Kdenlive.
    add_text(
        slide,
        SLIDE_W - MARGIN - 0.6,
        7.02,
        0.6,
        0.25,
        str(number),
        12,
        FOOTER,
        align=PP_ALIGN.RIGHT,
    )


# ---------------------------------------------------------------------------
# Dia's
# ---------------------------------------------------------------------------
def slide_1(prs: Presentation):
    s = new_slide(prs, dark=True)
    add_rect(s, 0.92, 1.80, 1.65, 0.09, BLUE)
    add_rect(s, 2.62, 1.80, 0.52, 0.09, TEAL)

    add_text(
        s,
        0.92,
        2.18,
        11.5,
        1.65,
        ["De Geautomatiseerde", "Digitale Werkplek"],
        36,
        WHITE,
        True,
        line_spacing=1.05,
    )
    add_text(
        s,
        0.92,
        4.12,
        11.4,
        1.15,
        [
            "Van lege server tot zelfherstellend platform",
            "met Infrastructure as Code, CI/CD & AI",
        ],
        22,
        SUBTITLE_DARK,
        line_spacing=1.18,
    )
    add_rect(s, 0.92, 6.18, 11.49, 0.02, RGBColor(0x33, 0x41, 0x55))
    add_text(s, 0.92, 6.42, 8.0, 0.4, "Overzicht & Live Demonstratie", 18, FOOTER)
    return s


def slide_2(prs: Presentation):
    s = new_slide(prs)
    add_slide_title(s, "1. De Moderne Open-Source Werkplek", 2)
    add_text(
        s,
        MARGIN,
        1.55,
        CONTENT_W,
        0.5,
        "Volledig zelf gehost, veilig en direct inzetbaar voor eindgebruikers:",
        20,
        MUTED,
    )

    gap = 0.42
    w = (CONTENT_W - 2 * gap) / 3
    y, h = 2.25, 3.90
    data = [
        ("1", "Nextcloud", "Veilige bestandsopslag & samenwerking", BLUE),
        ("2", "Euro-Office", "Volledige kantooromgeving in de browser", TEAL),
        ("3", "MijnBureau", "Centrale toegang tot alle bedrijfsapplicaties", BLUE),
    ]
    for i, (num, title, body, accent) in enumerate(data):
        x = MARGIN + i * (w + gap)
        add_card(s, x, y, w, h, accent)
        add_badge(s, x + 0.35, y + 0.42, num, accent)
        add_text(s, x + 0.35, y + 1.28, w - 0.7, 0.55, title, 26, DARK, True)
        add_divider(s, x + 0.35, y + 2.02, w - 0.7)
        add_text(s, x + 0.35, y + 2.25, w - 0.7, 1.35, body, 21, MUTED)
    return s


def slide_3(prs: Presentation):
    s = new_slide(prs)
    add_slide_title(s, "2. Drie Geautomatiseerde Bouwstenen", 3)

    gap = 0.46
    w = (CONTENT_W - 2 * gap) / 3
    y, h = 2.08, 4.55
    steps = [
        (
            "STAP 1",
            "Fundament als Code",
            "Proxmox LXC, OpenTofu & Ansible",
            "Servers uitrollen in minuten in plaats van dagen",
        ),
        (
            "STAP 2",
            "Zelfherstellend Platform",
            "Talos Linux & Kubernetes",
            "Minimaal, veilig en automatisch herstel bij uitval",
        ),
        (
            "STAP 3",
            "Automatische Uitrol (CI/CD)",
            "Forgejo (Git) & ArgoCD",
            "Elke codewijziging wordt automatisch en foutloos live gezet",
        ),
    ]
    for i, (label, title, sub, value) in enumerate(steps):
        x = MARGIN + i * (w + gap)
        add_card(s, x, y, w, h, BLUE if i != 1 else TEAL)
        add_text(s, x + 0.33, y + 0.36, w - 0.66, 0.36, label, 20, TEAL, True)
        add_text(s, x + 0.33, y + 0.78, w - 0.66, 0.95, title, 25, DARK, True)
        add_divider(s, x + 0.33, y + 1.85, w - 0.66)
        add_text(s, x + 0.33, y + 2.02, w - 0.66, 0.78, sub, 20, MUTED)
        add_text(s, x + 0.33, y + 2.90, w - 0.66, 0.36, "KERNWAARDE", 20, TEAL, True)
        add_text(s, x + 0.33, y + 3.30, w - 0.66, 1.15, value, 21, DARK, True)
        if i < 2:
            add_arrow(s, x + w + 0.075, y + 2.02, 0.31, 0.30, BLUE)
    return s


def slide_4(prs: Presentation):
    s = new_slide(prs)
    add_slide_title(s, "3. Live Demo: Van Wijziging naar Productie", 4)

    card_x, card_y, card_w, card_h = MARGIN, 1.72, CONTENT_W, 2.42
    add_rect(s, card_x, card_y, card_w, card_h, WHITE, RGBColor(0xBF, 0xDB, 0xFE), 1.2, True)
    add_rect(s, card_x + 0.35, card_y + 0.16, card_w - 0.7, 0.065, BLUE)

    block_w, arrow_w, inner_gap = 3.30, 0.42, 0.12
    step = block_w + arrow_w + 2 * inner_gap
    start_x = (SLIDE_W - (3 * block_w + 2 * arrow_w + 4 * inner_gap)) / 2
    flow = [
        "Aanpassing in demo-applicatie",
        "Publiceren via Forgejo (Git)",
        "Automatische uitrol via ArgoCD",
    ]
    for i, text in enumerate(flow):
        bx = start_x + i * step
        add_rect(s, bx, card_y + 0.52, block_w, 1.33, PALE_BLUE, FAINT, 0.75, True)
        add_text(
            s,
            bx + 0.18,
            card_y + 0.52,
            block_w - 0.36,
            1.33,
            text,
            21,
            DARK,
            True,
            align=PP_ALIGN.CENTER,
            anchor=MSO_ANCHOR.MIDDLE,
        )
        if i < 2:
            add_arrow(s, bx + block_w + inner_gap, card_y + 1.03, arrow_w, 0.30, BLUE)

    key_w = (CONTENT_W - 0.47) / 2
    points = [
        "Geen handmatige tussenkomst of downtime",
        "Volledig traceerbaar wie wat heeft aangepast",
    ]
    for i, text in enumerate(points):
        x = MARGIN + i * (key_w + 0.47)
        y = 4.62
        add_rect(s, x, y, key_w, 1.40, WHITE, FAINT, 1.0, True)
        add_rect(s, x + 0.28, y + 0.30, 0.07, 0.80, TEAL)
        add_text(
            s,
            x + 0.55,
            y + 0.25,
            key_w - 0.85,
            0.90,
            text,
            21,
            DARK,
            True,
            anchor=MSO_ANCHOR.MIDDLE,
        )
    return s


def slide_5(prs: Presentation):
    s = new_slide(prs)
    add_slide_title(s, "4. Versneld Gebouwd met OpenCode AI", 5)
    add_text(
        s,
        MARGIN,
        1.55,
        CONTENT_W,
        0.5,
        "AI als slimme co-piloot voor infrastructuur en automatisering:",
        20,
        MUTED,
    )

    gap = 0.50
    w = (CONTENT_W - gap) / 2
    y, h = 2.25, 3.85
    cols = [
        (
            "Toegankelijk & Snel",
            "Gebouwd met ondersteuning van OpenCode en gratis cloud-modellen om razendsnel te ontwikkelen.",
            BLUE,
        ),
        (
            "Toekomstbestendig & Privé",
            "Volledig klaar voor lokale AI-modellen: 100% datasoevereiniteit zonder externe cloudafhankelijkheid.",
            TEAL,
        ),
    ]
    for i, (title, body, accent) in enumerate(cols):
        x = MARGIN + i * (w + gap)
        add_card(s, x, y, w, h, accent)
        add_text(s, x + 0.30, y + 0.48, w - 0.60, 0.6, title, 26, DARK, True)
        add_divider(s, x + 0.30, y + 1.28, w - 0.60)
        add_text(s, x + 0.30, y + 1.52, w - 0.60, 2.0, body, 21, MUTED)
    return s


def slide_6(prs: Presentation):
    s = new_slide(prs)
    add_slide_title(s, "5. Wat levert dit op?", 6)

    gap = 0.46
    w = (CONTENT_W - 2 * gap) / 3
    y, h = 1.88, 4.42
    pillars = [
        (
            "1",
            "Snelheid & Herhaalbaarheid",
            "Complexe omgevingen zijn reproduceerbaar met één druk op de knop.",
        ),
        (
            "2",
            "Hogere Betrouwbaarheid",
            "Minder menselijke fouten door geautomatiseerde CI/CD-pijplijnen.",
        ),
        (
            "3",
            "Digitale Onafhankelijkheid",
            "Volledige controle over eigen data, open-source software en lokale AI.",
        ),
    ]
    for i, (num, title, body) in enumerate(pillars):
        x = MARGIN + i * (w + gap)
        add_card(s, x, y, w, h, TEAL)
        add_badge(s, x + 0.22, y + 0.42, num, TEAL, 0.66)
        add_text(s, x + 0.22, y + 1.30, w - 0.44, 1.05, title, 25, DARK, True)
        add_divider(s, x + 0.22, y + 2.52, w - 0.44)
        add_text(s, x + 0.22, y + 2.78, w - 0.44, 1.55, body, 21, MUTED)
    return s


def build_presentation(output: Path) -> Presentation:
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    prs.core_properties.title = "De Geautomatiseerde Digitale Werkplek"
    prs.core_properties.subject = "Overzicht & Live Demonstratie"
    prs.core_properties.author = "OpenCode"

    slide_1(prs)
    slide_2(prs)
    slide_3(prs)
    slide_4(prs)
    slide_5(prs)
    slide_6(prs)

    prs.save(output)
    return prs


def export_pngs(pptx: Path) -> None:
    """Converteert via LibreOffice naar PDF en daarna naar genummerde PNG's."""
    png_dir = pptx.parent / PNG_DIR
    png_dir.mkdir(parents=True, exist_ok=True)

    if shutil.which("libreoffice") is None:
        raise SystemExit("libreoffice niet gevonden in PATH")
    if shutil.which("pdftoppm") is None:
        raise SystemExit("pdftoppm niet gevonden in PATH")

    subprocess.run(
        [
            "libreoffice",
            "--headless",
            "--convert-to",
            "pdf",
            "--outdir",
            str(pptx.parent),
            str(pptx),
        ],
        check=True,
    )
    pdf = pptx.with_suffix(".pdf")
    if not pdf.exists():
        raise SystemExit(f"PDF niet aangemaakt: {pdf}")

    subprocess.run(
        ["pdftoppm", "-png", "-r", "150", str(pdf), str(png_dir / "slide")],
        check=True,
    )
    print(f"PNG's: {png_dir}/slide-1.png ... slide-{len(list(png_dir.glob('slide-*.png')))}.png")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        action="store_true",
        help="converteer de pptx daarna naar PDF en genummerde PNG's",
    )
    args = parser.parse_args()

    output = HERE / PPTX_NAME
    build_presentation(output)
    print(f"PPTX: {output}")

    if args.export:
        export_pngs(output)


if __name__ == "__main__":
    main()
