from __future__ import annotations

import hashlib
from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(r"D:\univer\4course\1sem\mwf\mwf_Olenchuk_vt232")
SOURCE = ROOT / "tmp" / "pdf-work" / "source-answers-current.docx"
OUTPUT = ROOT / "Відповіді_Use_of_English_B2_сторінки_1-45_зрозуміле_оформлення.docx"


TASKS = {
    "come": {
        "anchor": 32,
        "title": "Unit 1 - вправа A: COME",
        "rows": [
            (1, "come across", "find by chance"),
            (2, "come into", "inherit"),
            (3, "come round", "stop by, visit"),
            (4, "come up with", "think of and suggest"),
            (5, "come down with", "be taken ill with"),
            (6, "come round / come to", "regain consciousness"),
        ],
    },
    "go": {
        "anchor": 33,
        "title": "Unit 1 - вправа B: GO",
        "rows": [
            (1, "go ahead (with)", "start sth"),
            (2, "go on (with)", "continue doing"),
            (3, "go over", "examine / discuss in detail"),
            (4, "go with", "match"),
            (5, "go off", "explode"),
            (6, "go round", "move / travel around, visit"),
            (7, "go through", "suffer"),
            (8, "go off", "turn sour, start to decay"),
            (9, "go on", "happen"),
        ],
    },
    "be": {
        "anchor": 33,
        "title": "Unit 1 - вправа C: BE",
        "rows": [
            (1, "be on", "be shown / performed"),
            (2, "be over", "end"),
            (3, "be about to", "be ready to"),
            (4, "be for", "support, in favour of"),
            (5, "be up to", "do (usually sth wrong)"),
            (6, "be off", "leave"),
        ],
    },
    "look": {
        "anchor": 335,
        "title": "Unit 3 - вправа A: LOOK",
        "rows": [
            (1, "look after", "take care of"),
            (2, "look forward to", "expect sth pleasant to happen"),
            (3, "look into", "investigate"),
            (4, "look over", "inspect quickly"),
            (5, "look out", "warn somebody about potential danger"),
            (6, "look up", "try to find in a book or list"),
            (7, "look down on", "have a poor opinion of"),
            (8, "look up to", "respect, admire"),
        ],
    },
    "check_watch_show": {
        "anchor": 335,
        "title": "Unit 3 - вправа B: CHECK, WATCH, SHOW",
        "rows": [
            (1, "check in", "report one's arrival at a hotel / airport etc."),
            (2, "check out", "pay the bill and leave (a hotel / clinic etc.)"),
            (3, "watch out", "be careful about"),
            (4, "watch over", "care for sb or sth, especially because it is your responsibility"),
            (5, "show off", "try to make people notice and admire"),
            (6, "show up", "arrive, appear"),
        ],
    },
    "keep_hold_catch": {
        "anchor": 474,
        "title": "Unit 4 - вправа A: KEEP, HOLD, CATCH",
        "rows": [
            (1, "keep back", "reserve, not reveal"),
            (2, "keep off", "stay off, not approach"),
            (3, "keep on", "continue"),
            (4, "keep out", "not enter"),
            (5, "keep up", "maintain"),
            (6, "hold on", "wait for a short time"),
            (7, "hold on to", "prevent from being taken away"),
            (8, "hold up", "delay"),
            (9, "hold up", "rob"),
            (10, "catch up with", "reach"),
        ],
    },
    "carry_wear_work_move": {
        "anchor": 487,
        "title": "Unit 4 - вправа B: CARRY, WEAR, WORK, MOVE",
        "rows": [
            (1, "carry on", "continue"),
            (2, "carry out", "perform, conduct"),
            (3, "carry away", "over-excited"),
            (4, "wear out", "become thin, weak or unsuitable for further use"),
            (5, "wear out", "tired"),
            (6, "work out", "find a solution, discover"),
            (7, "work out", "take part in physical exercise"),
            (8, "move into", "start living in"),
            (9, "move out", "stop living in"),
        ],
    },
}


def hex_digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def clear_text_keep_drawings(paragraph) -> None:
    """Clear typed text in an image anchor paragraph without dropping its image."""
    p = paragraph._p
    for child in list(p):
        if child.tag == qn("w:pPr"):
            continue
        if child.tag != qn("w:r"):
            p.remove(child)
            continue
        for run_child in list(child):
            if run_child.tag in (qn("w:rPr"), qn("w:drawing"), qn("w:pict"), qn("w:object")):
                continue
            child.remove(run_child)
        if not any(c.tag in (qn("w:drawing"), qn("w:pict"), qn("w:object")) for c in child):
            p.remove(child)


def remove_paragraph(paragraph) -> None:
    parent = paragraph._p.getparent()
    if parent is not None:
        parent.remove(paragraph._p)


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)
    shd.set(qn("w:val"), "clear")


def set_cell_margins(cell, top=75, start=100, bottom=75, end=100) -> None:
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_table_borders(table) -> None:
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = qn(f"w:{edge}")
        node = borders.find(tag)
        if node is None:
            node = OxmlElement(f"w:{edge}")
            borders.append(node)
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), "5")
        node.set(qn("w:space"), "0")
        node.set(qn("w:color"), "C9D0D6")


def set_cell_text(cell, text: str, *, header=False, center=False, bold=False, fill=None) -> None:
    cell.text = ""
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    if fill:
        set_cell_shading(cell, fill)
    set_cell_margins(cell)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.keep_together = True
    run = p.add_run(str(text))
    run.font.name = "Arial"
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Arial")
    run.font.size = Pt(10)
    run.bold = bool(header or bold)
    if header:
        run.font.color.rgb = RGBColor(255, 255, 255)
    else:
        run.font.color.rgb = RGBColor(35, 39, 42)


def insert_paragraph_after(doc, cursor, text: str, *, note=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(4 if note else 8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    run = p.add_run(text)
    run.font.name = "Arial"
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Arial")
    if note:
        run.font.size = Pt(9)
        run.italic = True
        run.font.color.rgb = RGBColor(90, 96, 102)
    else:
        run.font.size = Pt(11)
        run.bold = True
        run.font.color.rgb = RGBColor(190, 76, 47)
    cursor.addnext(p._p)
    return p._p


def insert_table_after(doc, cursor, rows):
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [Inches(0.85), Inches(2.0), Inches(3.55)]
    table_width_dxa = 0
    for width in widths:
        table_width_dxa += int(width.twips)
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(table_width_dxa))
    tbl_w.set(qn("w:type"), "dxa")
    set_table_borders(table)

    headers = ("№ речення", "Фразове дієслово", "Значення з рамки")
    for i, (cell, label) in enumerate(zip(table.rows[0].cells, headers)):
        cell.width = widths[i]
        set_cell_text(cell, label, header=True, center=(i == 0), fill="BE4C2F")
    header_pr = table.rows[0]._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    header_pr.append(tbl_header)

    for row_index, values in enumerate(rows):
        row = table.add_row()
        row_pr = row._tr.get_or_add_trPr()
        row_pr.append(OxmlElement("w:cantSplit"))
        fill = "F7F8F9" if row_index % 2 == 0 else "FFFFFF"
        for i, (cell, value) in enumerate(zip(row.cells, values)):
            cell.width = widths[i]
            set_cell_text(cell, value, center=(i == 0), bold=(i == 0), fill=fill)

    table._tbl.getparent().remove(table._tbl)
    cursor.addnext(table._tbl)
    return table._tbl


def main() -> None:
    doc = Document(SOURCE)
    original_paragraphs = list(doc.paragraphs)
    media_before = {
        str(part.partname): hex_digest(part.blob)
        for part in doc.part.package.parts
        if str(part.partname).startswith("/word/media/")
    }

    # Keep the original textbook screenshots as anchors; remove only the red
    # answer text that is being replaced with clear sentence-to-meaning tables.
    clear_text_keep_drawings(original_paragraphs[33])
    clear_text_keep_drawings(original_paragraphs[335])
    clear_text_keep_drawings(original_paragraphs[487])
    remove_paragraphs = list(range(34, 57)) + list(range(336, 351)) + list(range(475, 487)) + list(range(488, 496))
    for index in sorted(remove_paragraphs, reverse=True):
        remove_paragraph(original_paragraphs[index])

    # Unit 1, Exercise A follows its page image. The short note explains the
    # relation between the three columns for all subsequent answer tables.
    anchor = original_paragraphs[32]._p
    cursor = insert_paragraph_after(
        doc,
        anchor,
        "У кожному рядку: номер речення з підручника, фразове дієслово з цього речення та відповідне значення з рамки.",
        note=True,
    )
    cursor = insert_paragraph_after(doc, cursor, TASKS["come"]["title"])
    cursor = insert_table_after(doc, cursor, TASKS["come"]["rows"])

    # Unit 1, exercises B and C share the second screenshot.
    cursor = original_paragraphs[33]._p
    for key in ("go", "be"):
        cursor = insert_paragraph_after(doc, cursor, TASKS[key]["title"])
        cursor = insert_table_after(doc, cursor, TASKS[key]["rows"])

    # Unit 3 exercises A and B share one screenshot.
    cursor = original_paragraphs[335]._p
    for key in ("look", "check_watch_show"):
        cursor = insert_paragraph_after(doc, cursor, TASKS[key]["title"])
        cursor = insert_table_after(doc, cursor, TASKS[key]["rows"])

    # Unit 4 exercise B's screenshot is anchored to the original first answer row.
    cursor = original_paragraphs[474]._p
    cursor = insert_paragraph_after(doc, cursor, TASKS["keep_hold_catch"]["title"])
    cursor = insert_table_after(doc, cursor, TASKS["keep_hold_catch"]["rows"])

    cursor = original_paragraphs[487]._p
    cursor = insert_paragraph_after(doc, cursor, TASKS["carry_wear_work_move"]["title"])
    cursor = insert_table_after(doc, cursor, TASKS["carry_wear_work_move"]["rows"])

    doc.save(OUTPUT)

    # Re-open and verify that all source screenshots are still present with
    # identical media bytes, and that the seven rebuilt exercise tables exist.
    check = Document(OUTPUT)
    media_after = {
        str(part.partname): hex_digest(part.blob)
        for part in check.part.package.parts
        if str(part.partname).startswith("/word/media/")
    }
    if media_before != media_after:
        raise RuntimeError("Media parts changed while rebuilding the answer blocks")
    tables = check.tables
    if len(tables) != 7:
        raise RuntimeError(f"Expected 7 answer tables, found {len(tables)}")
    for table in tables:
        if len(table.columns) != 3:
            raise RuntimeError("An answer table does not have three columns")
    print(f"Created: {OUTPUT}")
    print(f"Paragraphs: {len(check.paragraphs)}; answer tables: {len(tables)}; media files: {len(media_after)}")
    print("Verified: source media bytes unchanged")


if __name__ == "__main__":
    main()
