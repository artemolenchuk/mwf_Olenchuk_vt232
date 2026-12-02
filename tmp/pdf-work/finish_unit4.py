from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile
import hashlib

from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
from docx.text.paragraph import Paragraph


WORK = Path(r"D:\univer\4course\1sem\mwf\mwf_Olenchuk_vt232")
SOURCE = WORK / "tmp" / "pdf-work" / "source-answers.docx"
OUTPUT = WORK / "Відповіді_Use_of_English_B2_сторінки_1-45.docx"

ACCENT = "BE4C2F"
BLACK = "000000"


def set_run(run, text, *, size=12, bold=False, color=BLACK):
    run.text = text
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)


def clone_paragraph_after(anchor_element, ppr):
    new_element = OxmlElement("w:p")
    if ppr is not None:
        new_element.append(deepcopy(ppr))
    anchor_element.addnext(new_element)
    return new_element


def reformat_red_block(paragraph, title, lines):
    element = paragraph._p
    ppr = element.pPr
    for child in list(element):
        if child.tag == qn("w:pPr"):
            continue
        if child.tag == qn("w:r") and (
            child.xpath(".//w:drawing")
            or child.xpath(".//w:pict")
            or child.xpath(".//w:object")
        ):
            # Some highlighted answers share a paragraph with an existing
            # screenshot. Keep the image run and clear only any text in it.
            for text_node in child.xpath(".//w:t"):
                text_node.text = ""
            continue
        if child.tag == qn("w:r"):
            element.remove(child)

    set_run(paragraph.add_run(), title, size=14, bold=True, color=ACCENT)

    previous = element
    for line in lines:
        new_element = clone_paragraph_after(previous, ppr)
        new_paragraph = Paragraph(new_element, paragraph._parent)
        set_run(new_paragraph.add_run(), line)
        previous = new_element


def find_paragraph(prefix):
    for paragraph in doc.paragraphs:
        if paragraph.text.startswith(prefix):
            if paragraph._p.xpath(".//w:fldChar | .//w:instrText"):
                raise ValueError(f"Refusing to replace a field paragraph: {prefix}")
            return paragraph
    raise ValueError(f"Could not find paragraph starting with {prefix!r}")


def add_heading(text):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.keep_with_next = True
    set_run(paragraph.add_run(), text, size=14, bold=True, color=ACCENT)
    return paragraph


def add_label(text):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.keep_with_next = True
    set_run(paragraph.add_run(), text, size=12, bold=True)
    return paragraph


def add_body(text):
    paragraph = doc.add_paragraph()
    set_run(paragraph.add_run(), text)
    return paragraph


def add_gap():
    doc.add_paragraph()


doc = Document(str(SOURCE))

# The red passages in the retained answer key are rewritten as explicit
# definition-to-sentence mappings or as one item per line.
reformat_red_block(
    find_paragraph("COME - definitions in the order printed:"),
    "COME — definition number / sentence number",
    [
        "Definition 1: sentence 3",
        "Definition 2: sentence 2",
        "Definition 3: sentence 1",
        "Definition 4: sentence 6",
        "Definition 5: sentence 5",
        "Definition 6: sentence 4",
    ],
)
reformat_red_block(
    find_paragraph("GO - 1 start;"),
    "GO — meanings",
    [
        "1. start",
        "2. continue",
        "3. examine or discuss in detail",
        "4. match",
        "5. explode",
        "6. visit or travel around",
        "7. suffer",
        "8. turn sour or decay",
        "9. happen",
    ],
)
reformat_red_block(
    find_paragraph("BE - 1 be shown/performed;"),
    "BE — meanings",
    [
        "1. be shown or performed",
        "2. end",
        "3. be ready to",
        "4. support or be in favour of",
        "5. do, usually something wrong",
        "6. leave",
    ],
)
reformat_red_block(
    find_paragraph("GET - definitions in the order printed:"),
    "GET — definition number / sentence number",
    [
        "Definition 1: sentence 2",
        "Definition 2: sentence 5",
        "Definition 3: sentence 4",
        "Definition 4: sentence 1",
        "Definition 5: sentence 3",
    ],
)
reformat_red_block(
    find_paragraph("GET: get on/along with"),
    "GET — phrasal verb meanings",
    [
        "get on/along with — have a good relationship",
        "get away — escape",
        "get away with — avoid punishment",
        "get by — manage to live",
        "get over — overcome",
    ],
)
reformat_red_block(
    find_paragraph("PULL/THROW:"),
    "PULL / THROW — phrasal verb meanings",
    [
        "pull down — demolish",
        "pull over — move to the side of the road and stop",
        "throw out/away — get rid of",
    ],
)
reformat_red_block(
    find_paragraph("LOOK - definitions in the order printed:"),
    "LOOK — definition / sentence and phrasal verb",
    [
        "1. have a poor opinion of: 7, look down on",
        "2. respect or admire: 8, look up to",
        "3. warn about potential danger: 5, look out",
        "4. take care of: 1, look after",
        "5. expect something pleasant: 2, look forward to",
        "6. investigate: 3, look into",
        "7. inspect quickly: 4, look over",
        "8. find in a book or list: 6, look up",
    ],
)
reformat_red_block(
    find_paragraph("CHECK/WATCH/SHOW - definitions in the order printed:"),
    "CHECK / WATCH / SHOW — definition / sentence and phrasal verb",
    [
        "1. be careful about: 3, watch out",
        "2. care for someone or something: 4, watch over",
        "3. arrive or appear: 6, show up",
        "4. report one's arrival: 1, check in",
        "5. pay the bill and leave a hotel: 2, check out",
        "6. try to make people notice and admire: 5, show off",
    ],
)

# Unit 4 page 36 is already present. Add only practical work from pages 37-45.
doc.add_page_break()
add_heading("Phrasal Verbs (p. 37)")
add_label("A. KEEP, HOLD, CATCH")
for line in [
    "1. rob: sentence 9, held up",
    "2. prevent from being taken away: sentence 7, hold on to",
    "3. maintain: sentence 5, keep up",
    "4. reserve, not reveal: sentence 1, keep back",
    "5. reach: sentence 10, catch up with",
    "6. stay off, not approach: sentence 2, keep off",
    "7. continue: sentence 3, keep on",
    "8. delay: sentence 8, held up",
    "9. wait for a short time: sentence 6, hold on",
    "10. not enter: sentence 4, keep out",
]:
    add_body(line)

add_label("B. CARRY, WEAR, WORK, MOVE")
for line in [
    "1. start living in: sentence 8, move into",
    "2. continue: sentence 1, carry on",
    "3. find a solution or discover: sentence 6, work out",
    "4. stop living in: sentence 9, move out",
    "5. over-excited: sentence 3, carried away",
    "6. take part in physical exercise: sentence 7, working out",
    "7. perform or conduct: sentence 2, carried out",
    "8. tired: sentence 5, worn out",
    "9. become thin, weak or unsuitable for further use: sentence 4, wear out",
]:
    add_body(line)

add_gap()
add_heading("Words with Prepositions (pp. 37-38)")
add_label("A. Complete the blanks with prepositions")
add_body("Adjectives: bad at; bound to; close to; different from/to; full of; generous to sb; inferior to; separate from; superior to; terrified of.")
add_body("Nouns: a connection between/with; a decrease in; an increase in; a lack of; a reduction of.")
add_body("Verbs: arrive at a building; arrive in a city/country; depart from a place; differ from; divide sth between/among people; divide sth into parts; divide a number by another number; receive sth from sb; translate sth from one language into another.")
add_label("B. Complete the sentences")
add_body("1. from French into English; 2. at; 3. of; 4. between/among; 5. with; 6. into; 7. to; 8. in.")

add_gap()
add_heading("Grammar Revision: Determiners–Pronouns (p. 38)")
add_label("A. Text completion")
add_body("1. few; 2. everyone; 3. both; 4. nothing; 5. lot; 6. all/some/many; 7. neither; 8. every; 9. any; 10. some; 11. little; 12. little; 13. nobody; 14. either.")
add_label("B. Multiple choice")
add_body("1. B (those); 2. B (none of); 3. D (lots); 4. C (Neither); 5. C (Each); 6. B (a little); 7. C (whole); 8. D (Each one).")

add_gap()
add_heading("Words Easily Confused (pp. 40-41)")
add_body("A (1-5): 1 transfer; 2 travels; 3 transported; 4 transmitted; 5 transferred.")
add_body("B (1-5): 1 get; arrived; 2 appeared; reached; 3 come; 4 was approached; 5 arrived.")
add_body("C (1-3): 1 fetch; 2 delivered; 3 carry.")
add_body("D (1-8): 1 excursion/trip; 2 travels/journey; 3 voyage; 4 expeditions; 5 journey/trip; 6 cruise; 7 tour; 8 flight; trip.")
add_body("E (1-5): 1 ride; 2 direct; 3 leads; 4 guided; 5 lead.")
add_body("F (1-7): 1 way; 2 address; 3 way/route; street; 4 directions; street; 5 road/path; 6 path; 7 direction.")
add_body("G (1-8): 1 location; room; 2 site; 3 position; 4 place; 5 point; 6 places; 7 room/space; 8 space/place.")
add_body("H (1-5): 1 strange; 2 curious; 3 different; 4 foreign; 5 strange/peculiar.")

add_gap()
add_heading("Derivatives (p. 44)")
add_body("1. enthusiastic; 2. politician, diplomatic; 3. energetic; 4. memorise; 5. Personally, historic; 6. apologise; 7. psychological, emotional; 8. heroic; 9. symbolic; 10. artist; 11. medically; 12. boredom.")

add_gap()
add_heading("Examination Practice (pp. 44-45)")
add_label("A. A TAXI EXPERIENCE")
add_body("1. C (foreign); 2. D (trips); 3. B (reach); 4. B (something); 5. A (flight); 6. B (way); 7. A (away); 8. B (travelling); 9. D (in); 10. B (catch); 11. B (a little); 12. A (to).")
add_label("B. LIFE EXPECTANCY")
add_body("1. officially; 2. scientist; 3. biological; 4. scientific; 5. medical; 6. economic; 7. emphasise; 8. unhygienic; 9. summarise; 10. nutritious.")

doc.save(str(OUTPUT))

# Verify that all supplied screenshots remain byte-identical and no image was added.
with ZipFile(SOURCE) as source_zip, ZipFile(OUTPUT) as output_zip:
    source_media = {
        name: hashlib.sha256(source_zip.read(name)).hexdigest()
        for name in source_zip.namelist()
        if name.startswith("word/media/")
    }
    output_media = {
        name: hashlib.sha256(output_zip.read(name)).hexdigest()
        for name in output_zip.namelist()
        if name.startswith("word/media/")
    }
    if source_media != output_media:
        raise RuntimeError("Embedded images changed during editing.")

check = Document(str(OUTPUT))
required = [
    "Phrasal Verbs (p. 37)",
    "Words with Prepositions (pp. 37-38)",
    "Grammar Revision: Determiners–Pronouns (p. 38)",
    "Words Easily Confused (pp. 40-41)",
    "Derivatives (p. 44)",
    "A. A TAXI EXPERIENCE",
    "B. LIFE EXPECTANCY",
]
all_text = "\n".join(paragraph.text for paragraph in check.paragraphs)
missing = [text for text in required if text not in all_text]
if missing:
    raise RuntimeError(f"Missing sections: {missing}")

print(f"Saved: {OUTPUT}")
print(f"Paragraphs: {len(check.paragraphs)}; inline screenshots retained: {len(check.inline_shapes)}")
print(f"Media files verified byte-identical: {len(source_media)}")
