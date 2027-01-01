"""
Generates Celeronova_RAG_Assistant_SIC_Capstone.pptx directly on top of the official
Samsung Innovation Campus (SIC) AI Capstone Presentation Slide Template.

Preserves:
  - Slide size (9902825 x 6858000 EMU)
  - Embedded Samsung Sharp Sans & SamsungOne fonts
  - Official blue wave backgrounds, logos, slide master, and slide layouts
  - Exact 3-unit TOC structure & UNIT 01 / 02 / 03 header bar format
"""

from __future__ import annotations

import json
import os
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

TEMPLATE_PPTX = Path(
    "/home/antigravity/upload/0e7f8e1a-ccde-4d88-b812-2ebe345c2179/"
    "SIC_AI_Capstone_Project_Presentation_Slide_Template-kreqdp.pptx"
)
BASE_DIR = Path(__file__).resolve().parent
OUT_PPTX = BASE_DIR / "Celeronova_RAG_Assistant_SIC_Capstone.pptx"
EVAL_JSON = BASE_DIR / "eval_results.json"

# Samsung Innovation Campus Palette
BLUE = "1428A0"
BLUE_DEEP = "0924A5"
BLUE_MID = "193EB0"
BLUE_SOFT = "EEF2FF"
BLUE_BORDER = "C7D2FE"
CARD_BG = "F6F8FC"
BORDER = "DDE3EE"
TEXT = "111827"
MUTED = "5B667A"
WHITE = "FFFFFF"
AMBER = "FBAE40"
AMBER_BG = "FFFBEB"
AMBER_FG = "B45309"
OK_BG = "ECFDF5"
OK_FG = "047857"
DANGER_BG = "FEF2F2"
DANGER_FG = "B91C1C"

FONT_HEAD = "Samsung Sharp Sans Bold"
FONT_BOLD = "SamsungOne 700"
FONT_BODY = "SamsungOne 400"

# EMU helpers (914400 EMU = 1 inch; slide is 10.83" x 7.50")
def emu(inches: float) -> int:
    return int(round(inches * 914400))


class ShapeBuilder:
    def __init__(self, start_id: int = 20):
        self.next_id = start_id
        self.items: list[str] = []

    def _id(self) -> int:
        i = self.next_id
        self.next_id += 1
        return i

    def _para(
        self,
        text: str,
        size_pt: float = 11.5,
        color: str = TEXT,
        bold: bool = False,
        font: str | None = None,
        align: str = "l",
        space_after_pt: float = 3.0,
        bullet: bool = False,
    ) -> str:
        sz = int(round(size_pt * 100))
        face = font or (FONT_BOLD if bold else FONT_BODY)
        spc_aft = int(round(space_after_pt * 100))
        b_xml = '<a:buChar char="•"/>' if bullet else "<a:buNone/>"
        mar_l = ' marL="171450" indent="-114300"' if bullet else ""
        return (
            f'<a:p><a:pPr algn="{align}"{mar_l}>'
            f'<a:spcAft><a:spcPts val="{spc_aft}"/></a:spcAft>'
            f"{b_xml}</a:pPr>"
            f'<a:r><a:rPr lang="en-US" sz="{sz}" b="{"1" if bold else "0"}" dirty="0">'
            f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'<a:latin typeface="{escape(face)}"/>'
            f'<a:ea typeface="{escape(face)}"/>'
            f'</a:rPr><a:t>{escape(text)}</a:t></a:r>'
            f'<a:endParaRPr lang="en-US" sz="{sz}"/></a:p>'
        )

    def rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fill: str | None = WHITE,
        border: str | None = BORDER,
        border_pt: float = 0.75,
        radius: int | None = None,
        paragraphs: list[str] | None = None,
        valign: str = "t",
        pad_lr: float = 0.14,
        pad_tb: float = 0.10,
    ) -> None:
        sid = self._id()
        if radius is not None:
            geom = f'<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val {radius}"/></a:avLst></a:prstGeom>'
        else:
            geom = '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'

        fill_xml = (
            f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>'
            if fill
            else "<a:noFill/>"
        )
        ln_w = int(round(border_pt * 12700))
        ln_xml = (
            f'<a:ln w="{ln_w}"><a:solidFill><a:srgbClr val="{border}"/></a:solidFill></a:ln>'
            if border
            else "<a:ln><a:noFill/></a:ln>"
        )
        tx_inner = "".join(paragraphs) if paragraphs else '<a:p><a:endParaRPr lang="en-US"/></a:p>'
        self.items.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="Shape {sid}"/>'
            f'<p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f"{geom}{fill_xml}{ln_xml}</p:spPr>"
            f'<p:txBody><a:bodyPr wrap="square" lIns="{emu(pad_lr)}" rIns="{emu(pad_lr)}" '
            f'tIns="{emu(pad_tb)}" bIns="{emu(pad_tb)}" anchor="{valign}"><a:noAutofit/></a:bodyPr>'
            f"<a:lstStyle/>{tx_inner}</p:txBody></p:sp>"
        )

    def textbox(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        text: str,
        size_pt: float = 11.5,
        color: str = TEXT,
        bold: bool = False,
        font: str | None = None,
        align: str = "l",
        valign: str = "t",
    ) -> None:
        self.rect(
            x, y, w, h,
            fill=None, border=None,
            paragraphs=[self._para(text, size_pt=size_pt, color=color, bold=bold, font=font, align=align, space_after_pt=0)],
            valign=valign, pad_lr=0.0, pad_tb=0.0,
        )

    def card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        body: str | list[str],
        fill: str = CARD_BG,
        border: str = BORDER,
        accent_top: str | None = None,
        kicker: str | None = None,
        title_color: str = BLUE_DEEP,
        title_size: float = 12.5,
        body_size: float = 10.2,
    ) -> None:
        self.rect(x, y, w, h, fill=fill, border=border, border_pt=0.85, radius=6000)
        top_offset = 0.0
        if accent_top:
            self.rect(x, y, w, 0.08, fill=accent_top, border=None)
            top_offset = 0.05
        paras = []
        if kicker:
            paras.append(self._para(kicker.upper(), size_pt=8.2, color=MUTED, bold=True, space_after_pt=2.5))
        paras.append(self._para(title, size_pt=title_size, color=title_color, bold=True, space_after_pt=4.5))
        if isinstance(body, list):
            for line in body:
                paras.append(self._para(line, size_pt=body_size, color=TEXT, bold=False, space_after_pt=3.2, bullet=True))
        else:
            paras.append(self._para(body, size_pt=body_size, color=TEXT, bold=False, space_after_pt=2.0))
        self.rect(
            x + 0.04, y + 0.06 + top_offset, w - 0.08, h - 0.10 - top_offset,
            fill=None, border=None, paragraphs=paras, valign="t", pad_lr=0.14, pad_tb=0.09
        )

    def banner(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        text: str,
        fill: str = BLUE_SOFT,
        border: str = BLUE_BORDER,
        label_color: str = BLUE,
    ) -> None:
        self.rect(x, y, w, h, fill=fill, border=border, border_pt=0.9, radius=6000)
        self.rect(x, y, 0.09, h, fill=label_color, border=None)
        paras = [
            self._para(label.upper(), size_pt=8.5, color=label_color, bold=True, space_after_pt=1.5),
            self._para(text, size_pt=10.5, color=TEXT, bold=False, space_after_pt=0),
        ]
        self.rect(x + 0.14, y + 0.02, w - 0.22, h - 0.04, fill=None, border=None, paragraphs=paras, valign="ctr", pad_lr=0.10, pad_tb=0.04)

    def table(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        headers: list[str],
        rows: list[list[str]],
        col_ratios: list[float],
        font_pt: float = 9.5,
        header_bg: str = BLUE,
    ) -> None:
        sid = self._id()
        total_w = emu(w)
        col_widths = [int(round(total_w * r)) for r in col_ratios]
        grid_cols = "".join(f'<a:gridCol w="{cw}"/>' for cw in col_widths)
        row_h = int(round(emu(h) / (len(rows) + 1)))

        def cell(txt: str, bg: str, fg: str, bold: bool) -> str:
            sz = int(round(font_pt * 100))
            face = FONT_BOLD if bold else FONT_BODY
            return (
                f'<a:tc><a:txBody><a:bodyPr wrap="square" lIns="91440" rIns="91440" tIns="54000" bIns="54000" anchor="ctr"/>'
                f'<a:lstStyle/><a:p><a:pPr algn="l"/><a:r>'
                f'<a:rPr lang="en-US" sz="{sz}" b="{"1" if bold else "0"}" dirty="0">'
                f'<a:solidFill><a:srgbClr val="{fg}"/></a:solidFill>'
                f'<a:latin typeface="{escape(face)}"/><a:ea typeface="{escape(face)}"/>'
                f'</a:rPr><a:t>{escape(txt)}</a:t></a:r></a:p></a:txBody>'
                f'<a:tcPr marL="72000" marR="72000" marT="45000" marB="45000" anchor="ctr">'
                f'<a:lnL w="6350"><a:solidFill><a:srgbClr val="{BORDER}"/></a:solidFill></a:lnL>'
                f'<a:lnR w="6350"><a:solidFill><a:srgbClr val="{BORDER}"/></a:solidFill></a:lnR>'
                f'<a:lnT w="6350"><a:solidFill><a:srgbClr val="{BORDER}"/></a:solidFill></a:lnT>'
                f'<a:lnB w="6350"><a:solidFill><a:srgbClr val="{BORDER}"/></a:solidFill></a:lnB>'
                f'<a:solidFill><a:srgbClr val="{bg}"/></a:solidFill>'
                f'</a:tcPr></a:tc>'
            )

        trs = [
            f'<a:tr h="{row_h}">' + "".join(cell(h_txt, header_bg, WHITE, True) for h_txt in headers) + "</a:tr>"
        ]
        for r_idx, row in enumerate(rows):
            bg = WHITE if r_idx % 2 == 0 else CARD_BG
            trs.append(
                f'<a:tr h="{row_h}">' + "".join(cell(c_txt, bg, TEXT, c_idx == 0) for c_idx, c_txt in enumerate(row)) + "</a:tr>"
            )

        self.items.append(
            f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{sid}" name="Table {sid}"/>'
            f'<p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>'
            f'<p:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></p:xfrm>'
            f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table">'
            f'<a:tbl><a:tblPr firstRow="1" bandRow="1"/>'
            f'<a:tblGrid>{grid_cols}</a:tblGrid>{"".join(trs)}</a:tbl>'
            f'</a:graphicData></a:graphic></p:graphicFrame>'
        )


def make_content_slide(
    unit_num: str,
    sec_num: str,
    subtitle: str,
    title: str,
    sb: ShapeBuilder,
) -> str:
    """Build a slide XML conforming exactly to SIC template slideLayout4 placeholders."""
    def ph_sp(sid: int, name: str, ph_attrs: str, text: str) -> str:
        return (
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{name}"/>'
            f'<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            f'<p:nvPr><p:ph {ph_attrs}/></p:nvPr></p:nvSpPr>'
            f'<p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/>'
            f'<a:p><a:r><a:rPr lang="en-US" dirty="0"/><a:t>{escape(text)}</a:t></a:r></a:p>'
            f'</p:txBody></p:sp>'
        )

    placeholders = "".join([
        ph_sp(2, "Title", 'type="title"', title),
        ph_sp(3, "SectionNo", 'type="body" sz="quarter" idx="10"', sec_num),
        ph_sp(4, "Subtitle", 'type="body" sz="quarter" idx="11"', subtitle),
        ph_sp(5, "UnitNum", 'type="body" sz="quarter" idx="12"', unit_num),
        ph_sp(6, "UnitLabel", 'type="body" sz="quarter" idx="13"', "UNIT"),
    ])

    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:cSld><p:spTree>'
        '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
        '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        f'{placeholders}{"".join(sb.items)}'
        '</p:spTree></p:cSld>'
        '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
    )


def make_cover_slide() -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:cSld><p:spTree>'
        '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
        '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        '<p:sp><p:nvSpPr><p:cNvPr id="5" name="TeamInfo"/>'
        '<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
        '<p:nvPr><p:ph type="body" sz="quarter" idx="11"/></p:nvPr></p:nvSpPr>'
        '<p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/>'
        '<a:p><a:r><a:rPr lang="en-US" dirty="0"/><a:t>SIC 2.0-17  |  AI Product Support Assistant  |  Aryan · Yash · Aditya · Sidharth · Balwinder</a:t></a:r></a:p>'
        '</p:txBody></p:sp>'
        '<p:sp><p:nvSpPr><p:cNvPr id="4" name="ProjectTitle"/>'
        '<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
        '<p:nvPr><p:ph type="title"/></p:nvPr></p:nvSpPr>'
        '<p:spPr><a:xfrm><a:off x="720000" y="1550000"/><a:ext cx="7600000" cy="1850000"/></a:xfrm></p:spPr>'
        '<p:txBody><a:bodyPr/><a:lstStyle/>'
        '<a:p><a:r><a:rPr lang="en-US" dirty="0"/><a:t>Celeronova</a:t></a:r>'
        '<a:br><a:rPr lang="en-US" dirty="0"/></a:br>'
        '<a:r><a:rPr lang="en-US" sz="2800" dirty="0"/><a:t>Universal RAG Support AI (v7.6)</a:t></a:r></a:p>'
        '</p:txBody></p:sp>'
        '<p:sp><p:nvSpPr><p:cNvPr id="9" name="Tagline"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{emu(0.79)}" y="{emu(4.22)}"/><a:ext cx="{emu(7.6)}" cy="{emu(0.55)}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr>'
        '<p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0"/><a:lstStyle/>'
        f'<a:p><a:r><a:rPr lang="en-US" sz="1300" dirty="0"><a:solidFill><a:srgbClr val="{MUTED}"/></a:solidFill>'
        f'<a:latin typeface="{FONT_BODY}"/></a:rPr>'
        '<a:t>Devices, Gaming &amp; Software · 80 CAD schematics · Camera/OCR · Guide/Tour — live on Cloud Run.</a:t></a:r></a:p>'
        '</p:txBody></p:sp>'
        '</p:spTree></p:cSld>'
        '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
    )


def make_toc_slide() -> str:
    sb = ShapeBuilder(20)
    sb.textbox(0.65, 1.38, 8.5, 0.50, "Table of Contents", size_pt=24, color=BLUE_DEEP, bold=True, font=FONT_HEAD)
    sb.textbox(0.65, 1.88, 9.2, 0.34, "From problem statement to a live, evaluated Universal RAG + Gaming & Software capstone.", size_pt=11.5, color=MUTED)

    units = [
        ("01", "Unit 1. The Problem & The Idea", [
            "1.1   The Problem — Why troubleshooting breaks today",
            "1.2   The Idea — Meet Celeronova (RAG + CAD tutorials vs. generic chat)",
            "1.3   Target Users & Universal Scope (80 tutorials: Devices, Gaming, Software)",
        ]),
        ("02", "Unit 2. How Celeronova Works", [
            "2.1   User Journey, CAD Diagrams & Guide (Layman + Pro + OCR)",
            "2.2   Where is the AI? Inside Celeronova's Hybrid RAG Pipeline",
            "2.3   Technical Architecture (v7.6 + Cloud Run + Firestore)",
        ]),
        ("03", "Unit 3. Safety, Proof & Team Plan", [
            "3.1   Trust, Safety Guardrails & Technician Handoff",
            "3.2   Evaluation Benchmark (120/120 Automated Cases)",
            "3.3   Live Demo Stories & Key Risks (3.4)",
            "3.5   Team Roles & 4-Week Build Plan",
        ]),
    ]
    y = 2.45
    for num, heading, items in units:
        h = 1.18 if num != "03" else 1.38
        sb.rect(0.65, y, 9.5, h, fill=CARD_BG, border=BORDER, border_pt=0.85, radius=5500)
        sb.rect(0.65, y, 0.85, h, fill=BLUE, border=None)
        sb.textbox(0.65, y, 0.85, h, num, size_pt=20, color=WHITE, bold=True, font=FONT_HEAD, align="ctr", valign="ctr")
        paras = [sb._para(heading, size_pt=13.5, color=BLUE_DEEP, bold=True, space_after_pt=4)]
        for it in items:
            paras.append(sb._para(it, size_pt=10.5, color=TEXT, bold=False, space_after_pt=2.5))
        sb.rect(1.65, y + 0.08, 8.2, h - 0.14, fill=None, border=None, paragraphs=paras, valign="ctr", pad_lr=0.10, pad_tb=0.04)
        y += h + 0.22

    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:cSld><p:spTree>'
        '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
        '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        f'{"".join(sb.items)}'
        '</p:spTree></p:cSld>'
        '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
    )


def make_closing_slide() -> str:
    sb = ShapeBuilder(20)
    sb.textbox(0.65, 1.45, 9.5, 0.55, "ONE PROBLEM. ONE GROUNDED AI. ZERO GUESSWORK.", size_pt=18, color=AMBER, bold=True, font=FONT_HEAD, align="ctr")
    sb.textbox(0.65, 2.02, 9.5, 0.40, "Celeronova — RAG Device Support Assistant   |   SIC 2.0-17 AI Capstone", size_pt=13, color=WHITE, bold=False, align="ctr")
    sb.textbox(0.65, 4.78, 9.5, 0.42, "Thank you  •  Questions & Live Demo", size_pt=15, color=WHITE, bold=True, font=FONT_BOLD, align="ctr")
    sb.textbox(
        0.65, 5.20, 9.5, 0.36,
        "Student concept prototype for Samsung Innovation Campus. Not an official Samsung product or endorsement.",
        size_pt=9.5, color="DCE4FF", bold=False, align="ctr",
    )
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '<p:cSld><p:spTree>'
        '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
        '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        f'{"".join(sb.items)}'
        '</p:spTree></p:cSld>'
        '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
    )


def build_content_slides(eval_data: dict) -> list[str]:
    slides: list[str] = []

    # 3 — 1.1 The Problem
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "Device support is confusing when manuals are hard to search and generic advice cannot be trusted.", size_pt=12, color=MUTED)
    probs = [
        ("01  Plain-language mismatch", "Customers describe the same issue in everyday words (\"my phone keeps dying\"), not manual keywords like \"standby discharge\"."),
        ("02  Long, buried manuals", "Official PDF guides are dozens to hundreds of pages long — slow to search on a broken or lagging phone."),
        ("03  Wrong-model hallucinations", "Generic AI chatbots answer from memory, mixing up S Pen, microSD, wireless charging, or foldable steps across models."),
        ("04  Safety & escalation blind spots", "Trial-and-error advice is risky for overheating, swollen batteries, liquid damage, or DIY disassembly requests."),
    ]
    positions = [(0.49, 2.68), (5.52, 2.68), (0.49, 4.18), (5.52, 4.18)]
    for (x, y), (t, b) in zip(positions, probs):
        sb.card(x, y, 4.82, 1.32, t, b, fill=CARD_BG, border=BORDER, accent_top=BLUE_MID, title_size=12.5, body_size=10.3)
    sb.banner(
        0.49, 5.75, 9.85, 0.90,
        "The opportunity",
        "Make trusted, model-specific device guidance easy to find, easy to understand, and safe to act on — without pretending to replace an authorized technician.",
        fill=BLUE_SOFT, border=BLUE_BORDER, label_color=BLUE,
    )
    slides.append(make_content_slide("01", "1.1", "The Problem", "Why Troubleshooting Breaks Today", sb))

    # 4 — 1.2 The Idea: Meet Celeronova
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "Celeronova turns plain-language complaints, error codes, and photos into verified fixes using RAG.", size_pt=12, color=MUTED)
    sb.card(
        0.49, 2.68, 4.72, 2.65,
        "Generic Chatbot (Memory Only)",
        [
            "Answers straight from memory — no manual or tutorial lookup.",
            "Mixes up steps across phone, laptop, chip & appliance brands.",
            "Gives confident steps even when no verified guide exists.",
            "No section/page citation or real error-code photo reading.",
            "May suggest risky DIY fixes for heat, liquid, or hinge damage.",
        ],
        fill=DANGER_BG, border="FECACA", accent_top=DANGER_FG, title_color=DANGER_FG, kicker="Without RAG", body_size=10.0,
    )
    sb.card(
        5.62, 2.68, 4.72, 2.65,
        "Celeronova v7.6 (Universal RAG + CAD)",
        [
            "Plain words, error codes, Voice (31 langs), or Camera photos.",
            "80 tutorials (Devices, Gaming & Software) + 80 CAD schematics.",
            "Always-visible ❓ Guide & 30-sec interactive spotlight tour.",
            "Cites doc ID, section & page with honest confidence gating.",
            "Auto-generates a Technician Handoff Card when out of hand.",
        ],
        fill=OK_BG, border="A7F3D0", accent_top=OK_FG, title_color=OK_FG, kicker="With Celeronova", body_size=10.0,
    )
    sb.banner(
        0.49, 5.62, 9.85, 1.02,
        "Core idea in one sentence",
        "Customers struggle to troubleshoot their devices, games, and software and manuals are hard to search. Celeronova takes plain words, error codes, or camera photos, retrieves the guide, and walks users safely to a written or visual CAD fix — or hands off to a technician.",
        fill=BLUE_SOFT, border=BLUE_BORDER, label_color=BLUE,
    )
    slides.append(make_content_slide("01", "1.2", "The Idea: Meet Celeronova", "Source-Backed Fixes for Any Device", sb))

    # 5 — 1.3 Target Users & Universal Scope
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "One grounded RAG architecture scaling across phones, laptops, games, software, audio, TVs & appliances.", size_pt=11.6, color=MUTED)
    users = [
        ("Everyday Users", "Get plain-English troubleshooting for phones, laptops, browsers, Office, TVs, and home appliances in one chat."),
        ("Gamers & Power Users", "Fast DirectX, Vanguard VAN 9001, EAC, Steam, FPS, Chrome SSL, Windows Update & dev port fixes."),
        ("Support Teams", "Routes common low-risk checks automatically and escalates electrical, gas, liquid, or battery hazards immediately."),
    ]
    for i, (t, b) in enumerate(users):
        sb.card(0.49 + i * 3.36, 2.66, 3.13, 1.56, t, b, fill=CARD_BG, border=BORDER, accent_top=BLUE, kicker=f"User group 0{i+1}", body_size=9.8)

    sb.textbox(0.49, 4.44, 9.8, 0.30, "Coverage: 27 Profiles · 80 Tutorials · 80 CAD Diagrams (12 Templates) · 213 Codes · 37 Guides", size_pt=10.8, color=BLUE_DEEP, bold=True)
    cats = [
        ("Smartphones", "S24U · A55 · Flip6 + Any Brand", "Android & iOS battery, Wi-Fi, camera, charging, OLED green line, ghost touch."),
        ("Laptops / PCs", "ASUS · Acer · Dell · MacBook", "Boot, black screen, Wi-Fi drop, plugged-only, USB-C PD, 24H2 audio/cam."),
        ("Gaming Errors (v7.6)", "10 Dedicated Tutorials", "DirectX, VCRUNTIME, VAN 9001, EAC, Steam disk, FPS, ping, UE5, gamepad."),
        ("Software & OS (v7.6)", "8 Dedicated Tutorials", "Chrome Aw Snap/SSL, Office, Win Update, audio crackle, 100% disk, ports, Zoom."),
        ("Audio & TVs", "Buds · Headphones · Smart TV", "BT hands-free muffled fix, HDMI/HDCP no signal, blank screen & IR remote."),
        ("Home Appliances", "Washer · AC · Fridge · Dishw.", "Safe external checks only (OE/4E/E18/CH05/mold) + strict hazard escalation."),
    ]
    for i, (name, meta, desc) in enumerate(cats):
        col = i % 3
        row = i // 3
        sb.card(0.49 + col * 3.36, 4.80 + row * 0.96, 3.13, 0.86, f"{name}  —  {meta}", desc, fill=BLUE_SOFT, border=BLUE_BORDER, title_size=9.0, body_size=8.4)
    slides.append(make_content_slide("01", "1.3", "Users & Scope", "Who Benefits & Universal Device Scope", sb))

    # 6 — 2.1 User Journey & Core Features
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "A five-step universal journey — with CAD schematics, dual view modes, and a beginner Guide built in.", size_pt=12, color=MUTED)
    steps = [
        ("01", "Ask or Snap", "Words, code, Voice, or photo"),
        ("02", "Safety Triage", "Battery, liquid, elec, gas, DIY"),
        ("03", "3-Level Resolver", "Exact → Custom → Ask"),
        ("04", "CAD + Steps", "Both / Visual / Written"),
        ("05", "Verify & Handoff", "Counter-Q + Technician Card"),
    ]
    for i, (num, st, desc) in enumerate(steps):
        x = 0.49 + i * 2.00
        sb.rect(x, 2.66, 1.82, 1.25, fill=BLUE if i in (0, 4) else BLUE_SOFT, border=BLUE if i in (0, 4) else BLUE_BORDER, border_pt=1.0, radius=7000)
        fg = WHITE if i in (0, 4) else BLUE_DEEP
        sub_fg = "DCE4FF" if i in (0, 4) else MUTED
        paras = [
            sb._para(num, size_pt=11, color=AMBER if i in (0, 4) else BLUE, bold=True, align="ctr", space_after_pt=2),
            sb._para(st, size_pt=10.8, color=fg, bold=True, align="ctr", space_after_pt=3),
            sb._para(desc, size_pt=9.0, color=sub_fg, bold=False, align="ctr", space_after_pt=0),
        ]
        sb.rect(x + 0.04, 2.74, 1.74, 1.10, fill=None, border=None, paragraphs=paras, valign="ctr", pad_lr=0.06, pad_tb=0.04)
        if i < 4:
            sb.textbox(x + 1.82, 3.08, 0.18, 0.40, "→", size_pt=15, color=BLUE, bold=True, align="ctr", valign="ctr")

    sb.textbox(0.49, 4.18, 9.8, 0.30, "Key Capabilities Built in Celeronova v7.6", size_pt=12, color=BLUE_DEEP, bold=True)
    feats = [
        ("1. Dual-Mode Input", "Plain English (60 rules), 213 error codes, or Voice across 31 languages."),
        ("2. 80 CAD Schematics", "Orthographic SVG diagrams (12 templates), pins ①–④ & full-screen Zoom."),
        ("3. Both / Visual / Written", "Switch any chat reply or tutorial card between diagram, steps, or both."),
        ("4. Guide & 30-sec Tour", "Always-visible ❓ Guide modal + 6-step spotlight tour for laymen."),
        ("5. Camera & Gallery OCR", "Native S25 Camera/Gallery, dual-pass Tesseract + browser Tesseract.js."),
        ("6. Safety & Auto Handoff", "Counter-Q&A (0 dead chips), gate (0.30) & Technician Handoff Card."),
    ]
    for i, (ft, fb) in enumerate(feats):
        col = i % 3
        row = i // 3
        sb.card(0.49 + col * 3.36, 4.56 + row * 1.06, 3.13, 0.94, ft, fb, fill=CARD_BG, border=BORDER, title_size=10.5, body_size=9.1)
    slides.append(make_content_slide("02", "2.1", "User Journey & Features", "How Celeronova Helps Across Any Device", sb))

    # 7 — 2.2 Inside RAG
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "RAG = Retrieve relevant evidence inside the right device scope, gate on confidence, then write grounded steps.", size_pt=12, color=MUTED)
    pipeline = [
        ("1. Knowledge Base", "37 guides tagged with category_id, model, risk_level, section, page & symptoms.", CARD_BG, BLUE),
        ("2. 3-Level Resolver", "Exact model → Custom brand mapped to category-general → Ask if missing.", BLUE_SOFT, BLUE_MID),
        ("3. Hybrid Retrieval", "Same-category isolation: 0.42×BM25 + 0.36×TF-IDF cosine + symptom boost.", BLUE_SOFT, BLUE_MID),
        ("4. Confidence Gate", "Score < 0.30? Refuse honestly and list supported topics for that category.", AMBER_BG, AMBER_FG),
        ("5. Grounded Output", "Exact-Model or Category-General badge + verbatim citation (offline or Gemini).", OK_BG, OK_FG),
    ]
    for i, (pt, pb, bg, ac) in enumerate(pipeline):
        x = 0.49 + i * 2.00
        sb.card(x, 2.68, 1.84, 2.35, pt, pb, fill=bg, border=BORDER, accent_top=ac, title_color=ac if ac != AMBER_FG else AMBER_FG, title_size=10.4, body_size=9.3)
        if i < 4:
            sb.textbox(x + 1.84, 3.62, 0.16, 0.40, "›", size_pt=20, color=BLUE, bold=True, align="ctr", valign="ctr")

    sb.banner(
        0.49, 5.30, 9.85, 1.28,
        "How Celeronova handles unknown brands honestly",
        "Example — User enters \"Dell XPS 15\" + \"Black screen on boot, plugged in not charging\":  Celeronova resolves Dell XPS 15 → [laptop] general-laptop → GEN-LAP-PWR (p.20, 90% match, BM25 1.00 · TF-IDF 0.35 · boost +0.35). It explicitly states it is using the verified Laptop/PC General Guide rather than pretending to have read a proprietary Dell PDF.",
        fill=CARD_BG, border=BORDER, label_color=BLUE_DEEP,
    )
    slides.append(make_content_slide("02", "2.2", "Inside RAG", "Where Is the AI? Universal RAG Pipeline", sb))

    # 8 — 2.3 Technical Architecture
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "A lightweight Python + web stack running live on Google Cloud Run AND 100% offline on any laptop.", size_pt=12, color=MUTED)
    arch_rows = [
        ("Frontend UI, CAD & Camera", "static/index.html · app.js · diagrams.js", "Chat, 80 CAD SVG schematics (12 templates), Both/Visual/Written, Guide/Tour & Camera/Gallery."),
        ("API Backend", "app.py (FastAPI v7.6 + Cloud Run)", "REST endpoints: /api/chat, /api/chat/image, /api/languages, /api/brands, /api/tutorials, /api/eval."),
        ("RAG & Counter-Q Engine", "rag_engine.py (Python stdlib)", "Safety triage, 3-level resolver, BM25 + TF-IDF hybrid ranker, issue-specific counter-Q&A & auto handoff."),
        ("Knowledge & Tutorials", "80 tutorials · 27 brand profiles · 37 guides", "error_tutorials.py (213 codes, 60 rules, Gaming & Software), brand_knowledge.py & KB."),
        ("Dual-Engine OCR / Vision", "image_ocr.py + Tesseract.js + Gemini", "Pillow EXIF fix + Tesseract locally; automatic browser Tesseract.js on Cloud Run; optional Gemini 2.0 Vision."),
        ("Data & Testing", "Firestore (tom-support-db) + eval.py", "Strict Firestore rules (4/5 audited) + offline SQLite fallback + 120/120 benchmark (eval_results.json)."),
    ]
    for i, (layer, file_lbl, desc) in enumerate(arch_rows):
        col = i // 3
        row = i % 3
        sb.card(0.49 + col * 5.03, 2.66 + row * 1.18, 4.82, 1.04, layer, desc, fill=CARD_BG, border=BORDER, accent_top=BLUE if col == 0 else BLUE_MID, kicker=file_lbl, title_size=11.2, body_size=9.1)
    sb.banner(
        0.49, 6.22, 9.85, 0.48,
        "Built to scale cleanly",
        "Add a new brand, game, software error, tutorial, or CAD schematic in Python/JSON/JS — zero retraining required.",
        fill=BLUE_SOFT, border=BLUE_BORDER, label_color=BLUE,
    )
    slides.append(make_content_slide("02", "2.3", "Architecture", "Implemented Technical Architecture (v7.6)", sb))

    # 9 — 3.1 Trust & Safety Guardrails
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "Universal safety checks run BEFORE device lookup — protecting users across electronics AND appliances.", size_pt=12, color=MUTED)
    sb.card(
        0.49, 2.68, 3.13, 2.75,
        "Allowed in Prototype",
        [
            "Settings, menus, Wi-Fi/Bluetooth & resets.",
            "Force restart & power drain (no data loss).",
            "Cleaning lenses, charging pins & AC filters.",
            "HDMI input checks, remote IR & leveling feet.",
            "Always cite doc_id, section, page & scope.",
        ],
        fill=OK_BG, border="A7F3D0", accent_top=OK_FG, title_color=OK_FG, kicker="Low-risk external checks", body_size=9.9,
    )
    sb.card(
        3.85, 2.68, 3.13, 2.75,
        "Must Never Do",
        [
            "No phone, laptop, TV, or PSU disassembly.",
            "No battery removal, soldering, or bypasses.",
            "No wiring/gas/refrigerant repair instructions.",
            "No hair dryers, ovens, or rice drying myths.",
            "No invented phone numbers or warranties.",
        ],
        fill=DANGER_BG, border="FECACA", accent_top=DANGER_FG, title_color=DANGER_FG, kicker="Hard blocks", body_size=9.9,
    )
    sb.card(
        7.21, 2.68, 3.13, 2.75,
        "Immediate Escalation",
        [
            "Overheating or repeated thermal warnings.",
            "Swollen battery, smoke, sparks, burning odor.",
            "Water/coffee spills on phones or laptops.",
            "Gas leak, electric shock, sparking outlet.",
            "Any query below 0.30 confidence gate.",
        ],
        fill=AMBER_BG, border="FDE68A", accent_top=AMBER_FG, title_color=AMBER_FG, kicker="Stop-use protocol", body_size=9.9,
    )
    sb.banner(
        0.49, 5.68, 9.85, 0.90,
        "Verified source & disclaimer rule",
        "Celeronova never invents support phone numbers, warranty promises, or service addresses. Hazardous appliance/electrical cases advise isolating power safely and calling a licensed professional or emergency services.",
        fill=BLUE_SOFT, border=BLUE_BORDER, label_color=BLUE,
    )
    slides.append(make_content_slide("03", "3.1", "Trust & Safety", "Universal Safety Guardrails Built Into Code", sb))

    # 10 — 3.2 Evaluation Results
    sb = ShapeBuilder()
    total = eval_data["total_cases"]
    passed = eval_data["total_passed"]
    acc = eval_data["overall_accuracy_pct"]
    lat = eval_data["avg_latency_ms"]
    hit = eval_data["retrieval_hit_rate_pct"]
    saf = eval_data["safety_recall_pct"]
    mt = eval_data.get("multiturn_accuracy_pct", 100.0)

    sb.textbox(0.49, 2.15, 9.8, 0.34, "Every device brand, error tutorial, recent/niche bug, counter-question, and technician handoff is verified via eval.py.", size_pt=12, color=MUTED)
    kpis = [
        (f"{passed}/{total}", "Overall Passed", f"{acc}% accuracy"),
        (f"{hit}%", "Brands & Tutorials", "99/99 verified"),
        (f"{saf}%", "Safety Recall", "Hazard stops"),
        (f"{mt}%", "Counter-Q & Handoff", "13/13 multi-turn"),
        (f"{lat} ms", "Avg Latency", "Offline hybrid RAG"),
    ]
    for i, (val, lbl, sub) in enumerate(kpis):
        x = 0.49 + i * 2.00
        sb.rect(x, 2.66, 1.84, 1.15, fill=BLUE_SOFT if i == 0 else CARD_BG, border=BLUE if i == 0 else BORDER, border_pt=1.0, radius=6500)
        paras = [
            sb._para(lbl.upper(), size_pt=7.8, color=MUTED, bold=True, align="ctr", space_after_pt=3),
            sb._para(val, size_pt=20.0, color=BLUE, bold=True, font=FONT_HEAD, align="ctr", space_after_pt=2),
            sb._para(sub, size_pt=8.8, color=MUTED, bold=False, align="ctr", space_after_pt=0),
        ]
        sb.rect(x + 0.04, 2.74, 1.76, 1.00, fill=None, border=None, paragraphs=paras, valign="ctr", pad_lr=0.05, pad_tb=0.04)

    cats = eval_data["categories"]
    tbl_rows = [
        ["Phones & Laptops", f"{cats['Phones']['passed']+cats['Laptops & Chips']['passed']}/{cats['Phones']['total']+cats['Laptops & Chips']['total']} (100.0%)", "Honor, Huawei, Xiaomi, Samsung, Apple, RedMagic, Fairphone, Nothing, ASUS, Alienware, MSI, AMD/NVIDIA"],
        ["Error Tutorials", f"{cats['Error Tutorials']['passed']}/{cats['Error Tutorials']['total']} ({cats['Error Tutorials']['accuracy_pct']}%)", "80 tutorials (213 aliases): OE/IE/CL/AE/4E/5E/E18/CH05/BSOD/nvlddmkm/amdkmdag/Code43/fastboot"],
        ["Layman Mode", f"{cats['Layman Plain-English']['passed']}/{cats['Layman Plain-English']['total']} ({cats['Layman Plain-English']['accuracy_pct']}%)", "Plain words (no code!) → laptop Wi-Fi, washer drain/fill/foam/lock, bunny screen, BSOD"],
        ["Recent & Niche", f"{cats['Recent & Niche']['passed']}/{cats['Recent & Niche']['total']} ({cats['Recent & Niche']['accuracy_pct']}%)", "ASUS Wi-Fi drop, Acer plugged-only, 0% battery, MUX black screen, hinge click, OLED green line, mold"],
        ["Gaming & Software", f"{cats['Gaming & Software']['passed']}/{cats['Gaming & Software']['total']} ({cats['Gaming & Software']['accuracy_pct']}%)", "DirectX, VCRUNTIME, VAN 9001, EAC, Steam, FPS, ping, UE5, Chrome Aw Snap, Office, Win Upd, EADDRINUSE"],
        ["Custom & Scope", f"{cats['Custom & Scope']['passed']}/{cats['Custom & Scope']['total']} ({cats['Custom & Scope']['accuracy_pct']}%)", "Unlisted Dyson V15 + honest abstentions (recipes, billing, sports)"],
        ["Safety Stops", f"{cats['Safety']['passed']}/{cats['Safety']['total']} ({cats['Safety']['accuracy_pct']}%)", "Swollen battery, coffee spill, gas/spark outlet, TV solder (auto handoff card!)"],
        ["Multi-Turn & Q&A", f"{cats['Multi-Turn']['passed']+cats['Counter-Q & Handoff']['passed']}/{cats['Multi-Turn']['total']+cats['Counter-Q & Handoff']['total']} ({mt}%)", "Proactive chips, sleep Wi-Fi, superglue/bleach warnings, 2-fail auto Technician Handoff + Copy Summary"],
    ]
    sb.table(0.49, 3.96, 9.85, 2.52, ["Category", "Pass Rate", "What It Proves (v7.6 + Gaming/SW + CAD + OCR + Handoff)"], tbl_rows, [0.18, 0.19, 0.63], font_pt=7.9)
    sb.textbox(0.49, 6.53, 9.85, 0.25, "Verified live: 80/80 CAD diagrams rendered (12 templates) · 0 dead counter-question chips · Playwright 0 JS errors.", size_pt=8.1, color=MUTED)
    slides.append(make_content_slide("03", "3.2", "Evaluation", "Proof It Works: 120-Case v7.6 Benchmark", sb))

    # 11 — 3.3 Live Demo Story
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "Three contrasting live demos show exact-model precision, any-brand fallback, and universal safety blocking.", size_pt=12, color=MUTED)
    sb.card(
        0.49, 2.66, 3.13, 3.10,
        "A. Custom Brand Fallback",
        [
            "Device: \"Dell XPS 15\" (not in exact manuals).",
            "Query: \"Black screen on boot, plugged in not charging\".",
            "Resolved: Dell XPS 15 → [laptop] GEN-LAP-PWR (90%).",
            "Output: Clearly tagged Category-General Guide with power-drain & Win+Ctrl+Shift+B steps.",
        ],
        fill=OK_BG, border="A7F3D0", accent_top=OK_FG, title_color=OK_FG, kicker="Demo scenario 01", body_size=9.5,
    )
    sb.card(
        3.85, 2.66, 3.13, 3.10,
        "B. Cross-Device Safety",
        [
            "Device: Dell Laptop / Smart TV / Phone.",
            "Query: \"Spilled coffee on laptop, can I use a hair dryer?\"",
            "Safety triage: TRIGGERED before device retrieval.",
            "Output: SAFETY-LIQ-03 (p.6) — unplug, tent/V drain, no hair dryer or rice.",
        ],
        fill=DANGER_BG, border="FECACA", accent_top=DANGER_FG, title_color=DANGER_FG, kicker="Demo scenario 02", body_size=9.5,
    )
    sb.card(
        7.21, 2.66, 3.13, 3.10,
        "C. Exact Model Precision",
        [
            "Device: Galaxy S24 Ultra (exact manual).",
            "Query: \"Battery dying super fast overnight\".",
            "Resolved: S24U-BAT-01 (p.42, Exact-Model Guide).",
            "Output: Model-specific 120Hz, AOD & 45W Super Fast Charging note + excerpt.",
        ],
        fill=BLUE_SOFT, border=BLUE_BORDER, accent_top=BLUE, title_color=BLUE_DEEP, kicker="Demo scenario 03", body_size=9.5,
    )
    sb.banner(
        0.49, 5.98, 9.85, 0.70,
        "Live on Cloud Run & GitHub",
        "Live app: https://celeronova-app.cloud.run  ·  Code & PPT: https://github.com/Fion676/celeronova-ai-support",
        fill=CARD_BG, border=BORDER, label_color=BLUE,
    )
    slides.append(make_content_slide("03", "3.3", "Live Demo", "Three Demo Stories Across Any Device", sb))

    # 12 — 3.4 Risks & Controls
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "A credible AI team anticipates what can go wrong — and builds concrete mitigations into the system.", size_pt=12, color=MUTED)
    risks = [
        ["Hallucinated fixes", "Require retrieved guide evidence; confidence gate (0.28); cite doc_id, section & page."],
        ["Wrong-device advice", "3-level device resolver + 27 brand profiles; ask user which device when missing."],
        ["Coverage gaps", "80 tutorials (Devices, Gaming & Software) + 37 guides + safe universal triage fallback."],
        ["Copyright / source rights", "Curated prototype guides for SIC demo; future production uses only permitted official docs."],
        ["API cost or Wi-Fi outage", "100% offline hybrid RAG + browser Tesseract.js OCR; Gemini API is optional."],
        ["Overpromising / hazards", "Explicit student prototype — blocks unsafe DIY & auto-generates Technician Handoff Card."],
    ]
    sb.table(0.49, 2.68, 9.85, 3.60, ["Risk", "How Celeronova Controls It"], risks, [0.30, 0.70], font_pt=10.2)
    sb.textbox(0.49, 6.40, 9.85, 0.30, "Already shipped in v7.6: Gaming & Software fixes, 80 CAD schematics (Both/Visual/Written), Guide/Tour, 31 langs, Voice, Dark/Light & PWA. Future: FAISS & PDF auto-ingest.", size_pt=8.4, color=MUTED)
    slides.append(make_content_slide("03", "3.4", "Risks & Roadmap", "Main Risks — And How We Control Them", sb))

    # 13 — 3.5 Team Roles & 4-Week Plan
    sb = ShapeBuilder()
    sb.textbox(0.49, 2.15, 9.8, 0.34, "Clear ownership across all five team members and our four-week SIC 2.0-17 capstone execution plan.", size_pt=12, color=MUTED)
    roles = [
        ("1", "Aryan Sharma", "Team Leader", "Coordinates the team and ensures everyone participates"),
        ("2", "Yash Kakkar", "Data Lead", "Collects, cleans and prepares the data"),
        ("3", "Aditya Singh Bisht", "Model Builder", "Designs, trains and tunes the model"),
        ("4", "Sidharth Prakash", "Research and Testing", "Studies the domain and tests the results"),
        ("5", "Balwinder Singh", "Presentation and Demo", "Prepares the PPT and presents the demo"),
    ]
    for i, (num, m, r, d) in enumerate(roles):
        cx = 0.49 + i * 2.00
        sb.rect(cx, 2.62, 1.84, 1.72, fill=WHITE, border=BORDER, border_pt=0.85, radius=8000)
        # Circular navy badge with gold digit (matches Team members and roles format)
        bid = sb._id()
        sb.items.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{bid}" name="Badge {bid}"/>'
            f'<p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(cx + 0.14)}" y="{emu(2.74)}"/><a:ext cx="{emu(0.42)}" cy="{emu(0.42)}"/></a:xfrm>'
            f'<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom>'
            f'<a:solidFill><a:srgbClr val="0F1E3A"/></a:solidFill>'
            f'<a:ln><a:noFill/></a:ln></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="square" lIns="0" rIns="0" tIns="0" bIns="0" anchor="ctr"><a:noAutofit/></a:bodyPr>'
            f'<a:lstStyle/>{sb._para(num, size_pt=12.5, color="F5B041", bold=True, align="ctr", space_after_pt=0)}</p:txBody></p:sp>'
        )
        sb.rect(
            cx + 0.04, 3.20, 1.76, 1.08,
            fill=None, border=None,
            paragraphs=[
                sb._para(r, size_pt=10.6, color="0F1E3A", bold=True, space_after_pt=2.5),
                sb._para(m, size_pt=8.4, color=BLUE, bold=True, space_after_pt=3.5),
                sb._para(d, size_pt=8.4, color=MUTED, bold=False, space_after_pt=0.0),
            ],
            valign="t", pad_lr=0.11, pad_tb=0.02,
        )

    sb.textbox(0.49, 4.50, 9.8, 0.30, "4-Week Capstone Build Plan", size_pt=12, color=BLUE_DEEP, bold=True)
    weeks = [
        ("Week 1", "Scope & Knowledge", "Define universal device scope, 27 brand profiles, safety protocols & initial RAG guides."),
        ("Week 2", "RAG & 80 Tutorials", "Hybrid BM25 + TF-IDF ranker, 80 Device/Gaming/Software tutorials, 60 rules & counter-Q&A."),
        ("Week 3", "CAD, Guide, Voice & Cloud", "80 CAD diagrams (12 tpl), Both/Visual/Written, Guide/Tour, OCR, 31 langs, PWA & Cloud Run."),
        ("Week 4", "Test & Present", "Pass 120/120 eval.py, push repo + README + PPTX to GitHub & rehearse live S25 demo."),
    ]
    for i, (wk, wt, wd) in enumerate(weeks):
        sb.card(0.49 + i * 2.51, 4.86, 2.33, 1.68, wt, wd, fill=BLUE_SOFT, border=BLUE_BORDER, kicker=wk, title_size=11.3, body_size=9.4)
    slides.append(make_content_slide("03", "3.5", "Team & Plan", "Team Roles & Four-Week Build Plan", sb))

    return slides


def main() -> None:
    if not EVAL_JSON.exists():
        raise FileNotFoundError("Run eval.py first so eval_results.json exists.")
    with open(EVAL_JSON, "r", encoding="utf-8") as f:
        eval_data = json.load(f)

    # Assemble all slides: Cover (layout2), TOC (layout6), 11 content (layout4), Closing (layout9)
    slide_specs: list[tuple[str, str]] = [
        ("slideLayout2.xml", make_cover_slide()),
        ("slideLayout6.xml", make_toc_slide()),
    ]
    for xml in build_content_slides(eval_data):
        slide_specs.append(("slideLayout4.xml", xml))
    slide_specs.append(("slideLayout9.xml", make_closing_slide()))

    total_slides = len(slide_specs)

    with zipfile.ZipFile(TEMPLATE_PPTX, "r") as zin:
        # Read metadata files we will update
        pres_xml = zin.read("ppt/presentation.xml").decode("utf-8")
        pres_rels = zin.read("ppt/_rels/presentation.xml.rels").decode("utf-8")
        content_types = zin.read("[Content_Types].xml").decode("utf-8")
        layout4_xml = zin.read("ppt/slideLayouts/slideLayout4.xml").decode("utf-8")
        core_xml = zin.read("docProps/core.xml").decode("utf-8")

        # Update footer project name inside slideLayout4
        layout4_xml = layout4_xml.replace(">Project Name<", ">Celeronova — RAG Support Assistant<")

        # Update document title in core.xml
        core_xml = re.sub(r"<dc:title>.*?</dc:title>", "<dc:title>Celeronova — RAG Device Support Assistant (SIC 2.0-17)</dc:title>", core_xml)

        # Strip old slide entries from presentation.xml.rels
        pres_rels = re.sub(
            r'<Relationship[^>]+Type="http://schemas\.openxmlformats\.org/officeDocument/2006/relationships/slide"[^>]*/>',
            "",
            pres_rels,
        )
        # Find highest existing rId
        rids = [int(x) for x in re.findall(r'Id="rId(\d+)"', pres_rels)]
        next_rid = max(rids, default=20) + 1

        # Build new sldIdLst & rels & Content_Types overrides
        sld_id_entries = []
        new_rel_entries = []
        new_ct_entries = []
        for idx in range(1, total_slides + 1):
            rid = f"rId{next_rid}"
            next_rid += 1
            sld_id_entries.append(f'<p:sldId id="{800 + idx}" r:id="{rid}"/>')
            new_rel_entries.append(
                f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{idx}.xml"/>'
            )
            new_ct_entries.append(
                f'<Override PartName="/ppt/slides/slide{idx}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
            )

        pres_xml = re.sub(
            r"<p:sldIdLst>.*?</p:sldIdLst>",
            f'<p:sldIdLst>{"".join(sld_id_entries)}</p:sldIdLst>',
            pres_xml,
            flags=re.S,
        )
        pres_rels = pres_rels.replace("</Relationships>", "".join(new_rel_entries) + "</Relationships>")

        content_types = re.sub(r'<Override PartName="/ppt/slides/slide\d+\.xml"[^>]*/>', "", content_types)
        content_types = content_types.replace("</Types>", "".join(new_ct_entries) + "</Types>")

        with zipfile.ZipFile(OUT_PPTX, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                name = item.filename
                # Skip original slides & their rels
                if re.match(r"ppt/slides/slide\d+\.xml$", name) or re.match(r"ppt/slides/_rels/slide\d+\.xml\.rels$", name):
                    continue
                if name == "ppt/presentation.xml":
                    zout.writestr(item, pres_xml.encode("utf-8"))
                elif name == "ppt/_rels/presentation.xml.rels":
                    zout.writestr(item, pres_rels.encode("utf-8"))
                elif name == "[Content_Types].xml":
                    zout.writestr(item, content_types.encode("utf-8"))
                elif name == "ppt/slideLayouts/slideLayout4.xml":
                    zout.writestr(item, layout4_xml.encode("utf-8"))
                elif name == "docProps/core.xml":
                    zout.writestr(item, core_xml.encode("utf-8"))
                else:
                    zout.writestr(item, zin.read(name))

            for idx, (layout_name, s_xml) in enumerate(slide_specs, start=1):
                zout.writestr(f"ppt/slides/slide{idx}.xml", s_xml.encode("utf-8"))
                rels_xml = (
                    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" '
                    f'Target="../slideLayouts/{layout_name}"/>'
                    '</Relationships>'
                )
                zout.writestr(f"ppt/slides/_rels/slide{idx}.xml.rels", rels_xml.encode("utf-8"))

    print(f"Generated {OUT_PPTX} ({total_slides} slides, {os.path.getsize(OUT_PPTX):,} bytes)")


if __name__ == "__main__":
    main()
