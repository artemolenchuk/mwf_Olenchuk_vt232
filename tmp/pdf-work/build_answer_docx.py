from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = r"D:\univer\4course\1sem\mwf\mwf_Olenchuk_vt232\Відповіді_Use_of_English_B2_сторінки_1-36.docx"

units = [
    ("Unit 1 printed pages 6 to 15", [
        ("Collocations and expressions A", [
            "get - better; reach - a decision; come - to terms with; get - into trouble; get - dark.",
            "go/get - to sleep; get - rid of; get - ready; get - the sack; come - in handy.",
            "get - revenge; go - red; reach - an agreement; get - lost; get - the job.",
            "get - on sb's nerves; get - off sb's back; get - down to business; go - over the top; get - even with.",
        ]),
        ("Collocations and expressions B", [
            "1. in charge of",
            "2. in trouble with",
            "3. on the safe side",
            "4. in search of",
            "5. in his shoes",
            "6. on top of",
        ]),
        ("Collocations and expressions C", [
            "a pair of pyjamas; a flash of lightning; a pint/can of beer; a set of traffic lights; a bunch of flowers.",
            "a sheet of paper; a bar of soap; a pair of sunglasses; a flock of birds; a tube of toothpaste.",
            "a pair of scissors; a flock of sheep; a set of rules; a clap of thunder; a swarm of bees.",
        ]),
        ("Phrasal verbs Come Go and Be", [
            "COME - definitions in the order printed: 3, 2, 1, 6, 5, 4.",
            "GO - 1 start; 2 continue; 3 examine/discuss in detail; 4 match; 5 explode; 6 visit/travel around; 7 suffer; 8 turn sour/decay; 9 happen.",
            "BE - 1 be shown/performed; 2 end; 3 be ready to; 4 support/be in favour of; 5 do (usually something wrong); 6 leave.",
        ]),
        ("Words with prepositions A", [
            "Adjectives: excellent at; experienced in; happy for sb; happy with/about sth; proud of; respected for; responsible for.",
            "Nouns: an answer to; an expert on/in/at; (take) pride in; a reply to; a report on; an opportunity for.",
            "Verbs: associate with; concentrate on; congratulate sb on; cooperate with; deal with; include in; praise sb for sth; provide sb with sth; provide sth for sb; succeed in; supply sb with sth; supply sth to sb.",
        ]),
        ("Words with prepositions B", [
            "1. for",
            "2. with",
            "3. with",
            "4. in",
            "5. for",
            "6. of",
            "7. to",
            "8. for; on",
        ]),
        ("Grammar revision Tenses A", [
            "1 has; 2 had; 3 was; 4 was; 5 is; 6 are; 7 be; 8 Do; 9 did; 10 were; 11 been; 12 has.",
        ]),
        ("Grammar revision Tenses B", [
            "1. While Mary was having a bath, I was cooking her favourite dish because I wanted to surprise her. When she came into the kitchen, she couldn't believe her eyes.",
            "2. I have been looking for my black belt for the past hour and I still haven't found it. Have you seen it? ... you lent it to your brother about a week ago. He hasn't/didn't give it back. I bet he has been wearing it all week. Mark has already left. He got up about an hour before you did.",
            "3. I have been working on this project since this morning, but I haven't finished it yet.",
        ]),
        ("Examination practice A", [
            "1 is; 2 with; 3 and/or; 4 ago; 5 used to; 6 make/reach; 7 as; 8 with; 9 did; 10 for; 11 had; 12 will.",
        ]),
        ("Examination practice B", [
            "1. We have not been abroad for a long time.",
            "2. How long have they been living in the suburbs?",
            "3. She has never had trouble with the authorities before.",
            "4. When Carl was young, he used to go to a holiday camp every summer.",
            "5. After the earthquake, the government provided the homeless with food and medicine.",
            "6. The last time Lucy visited me was in February.",
            "7. How long is it since he bought this car?",
            "8. I last came down with a cold ages ago.",
        ]),
        ("Words easily confused A to H", [
            "A (1-5): profession; job; work; employment; occupation.",
            "B (1-3): task; duty; course.",
            "C (1-6): assistant; attendant; employees/employer; clerk; colleagues; officer.",
            "D (1-4): party; staff; party; crew.",
            "E (1-5): challenge; aim/goal; ambition, goals; success; intention.",
            "F (1-6): succeeded; deal/cope; fulfilled; facing; achieved; dealt.",
            "G (1-4): operate; ran; undertake; managed/ran.",
            "H (1-3): experience, qualifications; qualities, skills; experience.",
        ]),
        ("Derivatives A to C", [
            "A: adjective; noun; verb; adverb; adverb; adjective.",
            "B: 1 C (attraction); 2 B (angry); 3 C (safely); 4 A (difference); 5 A (photographer); 6 C (active); 7 B (successfully).",
            "C: 1 comfortable; 2 brighten; 3 dangerous; 4 peaceful; 5 robber; 6 solution; 7 happily; 8 sleepy.",
        ]),
        ("Examination practice A", [
            "1 B (job); 2 D (assistant); 3 C (at); 4 B (able); 5 A (across); 6 A (it); 7 B (over); 8 A (staff); 9 D (for); 10 C (colleagues); 11 B (deal with); 12 C (got).",
        ]),
        ("Examination practice B", [
            "1 suggestion; 2 amusement; 3 favourite; 4 noisy; 5 normally; 6 luckily; 7 helpful; 8 apologised; 9 angry; 10 decision.",
        ]),
    ]),
    ("Unit 2 printed pages 16 to 25", [
        ("Prepositional phrases A", [
            "on a farm; at work; in town; at university; in the country; on the right/left; in the North; at 17 Walkley Road; on the outskirts; on an island.",
            "in prison; at/on the back of; at the door; in the mountains; at the crossroads; in a queue; at school; in the suburbs; in rows/a row; in/on Park Avenue.",
        ]),
        ("Prepositional phrases B", [
            "1 at; 2 in; 3 at; 4 on a boat ride, on the river; 5 in/on; 6 in; 7 at/on; 8 in front of.",
        ]),
        ("Prepositional phrases C", [
            "1 on Tuesday, at the very latest; 2 for life, on having; 3 in twenty minutes, in the meantime; 4 in the beginning, on/for my birthday; 5 out of date; 6 at the beginning; 7 from now on; 8 for ages, at the weekend; 9 on such a nice day; 10 at the moment, in a while; 11 by day; 12 by now.",
        ]),
        ("Phrasal verbs Get Pull and Throw", [
            "GET - definitions in the order printed: 2, 5, 4, 1, 3.",
            "GET: get on/along with - have a good relationship; get away - escape; get away with - avoid punishment; get by - manage to live; get over - overcome.",
            "PULL/THROW: pull down - demolish; pull over - move to the side of the road and stop; throw out/away - get rid of.",
        ]),
        ("Words with prepositions A", [
            "Adjectives: amazed at/by; careful with/of/about; crowded with; fed up with; ready for; satisfied with.",
            "Nouns: a description of; a failure in; a search for; a solution to.",
            "Verbs: distinguish between; experiment with; glance at; hear about/of; hear from; join in; regard as; remind sb about/of sth; remind sb of sb/sth; smile at/to; specialise in; stare at; vote for/against; provide sb with sth.",
        ]),
        ("Words with prepositions B", [
            "1 about/of; 2 from; 3 of; 4 with; 5 to; 6 in; 7 at; 8 about/of; 9 for; 10 of.",
        ]),
        ("Grammar revision relative clauses and clauses of time A", [
            "1 who; 2 whose; 3 where; 4 why; 5 which/that; 6 whom; 7 which; 8 when.",
        ]),
        ("Grammar revision relative clauses and clauses of time B", [
            "1 B; 2 C; 3 B; 4 A; 5 D; 6 B; 7 C; 8 D; 9 A; 10 C.",
        ]),
        ("Examination practice A", [
            "1 B (on); 2 C (come); 3 A (who is sitting); 4 D (from); 5 D (the sleeves of which); 6 B (when you pay); 7 D (by); 8 B (in which); 9 A (as soon as); 10 C (where).",
        ]),
        ("Examination practice B", [
            "1 in which I lived; 2 know the reason why; 3 who wish to get up; 4 which caused him to fail; 5 until he (had) checked; 6 most of which; 7 whose surgery is; 8 (that/which) he took part in / in which he took part.",
        ]),
        ("Words easily confused A to G", [
            "A (1-9): observing; see/notice; regarded/watched/observed; look; stare; saw/watched; glanced/looked; noticing; glanced/looked.",
            "B (1-4): detected; find out; discovered; invented.",
            "C (1-5): investigate; research; look up; looking for; explore.",
            "D (1-5): effort; trial; attempt; experiments; trial.",
            "E (1-6): spectators; onlookers; sightseers; audience; witnesses; viewers.",
            "F (1-4): recognise; memorise; remind; recall.",
            "G (1-8): vision/sight; view; sight; sights; scene; image; scene; views.",
        ]),
        ("Derivatives", [
            "1 beautifully; 2 peaceful; 3 championship, sponsorship; 4 homeless; 5 colourful; 6 carelessly; 7 unhelpful; 8 sleepy; 9 partnership, unsuccessful; 10 powerful; 11 valueless; 12 guilty; 13 successfully; 14 painlessly; 15 harmless.",
        ]),
        ("Examination practice A", [
            "1 B (reminds); 2 A (which); 3 C (audience's); 4 A (life); 5 B (when); 6 C (scenes); 7 B (efforts); 8 D (with); 9 A (When); 10 A (glancing); 11 B (at); 12 C (sight).",
        ]),
        ("Examination practice B", [
            "1 friendship; 2 relationship; 3 wonderful; 4 valuable; 5 carefully; 6 thoughtful; 7 doubtful; 8 sensible; 9 untruthful; 10 useless.",
        ]),
    ]),
    ("Unit 3 printed pages 26 to 35", [
        ("Expressions with day year and time A", [
            "in this day and age; day by/after day; all year round; year after year; at this time of the year; for a period of time; from time to time; for the first time; at the right time; in sb's free time; in no time; have no time for; take time off work.",
        ]),
        ("Expressions with day year and time B", [
            "1 on time; 2 for the time being; 3 ahead of its time; 4 pass the time; 5 the other day; 6 in time; 7 call it a day; 8 time and time again; 9 at times; 10 all day long.",
        ]),
        ("Collocations with hold run catch and keep C", [
            "1 caught in the act; 2 keep an eye on; 3 catch everyone's attention; 4 run in my family; 5 keep her company; 6 keep in touch; 7 running a business; 8 keep a promise; 9 catch his breath; 10 keep in mind; 11 held our breath; 12 running to catch the bus; 13 keep a secret; 14 held hands.",
        ]),
        ("Phrasal verbs Look Check Watch and Show", [
            "LOOK - definitions in the order printed: 7, 8, 5, 1, 2, 3, 4, 6.",
            "CHECK/WATCH/SHOW - definitions in the order printed: 3, 4, 6, 1, 2, 5.",
        ]),
        ("Words with prepositions A", [
            "Adjectives: accustomed to; addicted to; amused at/with/by; astonished by/at; (un)aware of; crazy about; cruel to; curious about; delighted with; enthusiastic about; excited about; familiar to sb; familiar with sb/sth; famous for; fond of; impressed by/with; interested in; keen on; known as; pleased with; rude to; typical of.",
            "Nouns: knowledge of/about; a rise in; (feel) sympathy for; a talent for; a taste of (=flavour/brief experience); a taste for (=preference). Verbs: fill sth with sth; involve in; know about.",
        ]),
        ("Words with prepositions B", [
            "1 about; 2 with; 3 of; 4 as; 5 on; 6 to; 7 in; 8 for.",
        ]),
        ("Grammar revision adverbs comparisons articles uncountables A", [
            "1 most; 2 of/in; 3 very/rather; 4 the; 5 a; 6 as; 7 more; 8 more; 9 like; 10 same; 11 as; 12 lots; 13 one; 14 in; 15 as.",
        ]),
        ("Grammar revision adverbs comparisons articles uncountables B", [
            "1 A (rather); 2 D (the largest); 3 B (as big as); 4 D (no article); 5 B (the Alps); 6 A (higher); 7 C (to); 8 C (much); 9 A (the same); 10 C (like); 11 B (far).",
        ]),
        ("Examination practice A", [
            "1 is; 2 as; 3 the; 4 for example; 5 a; 6 same; 7 as; 8 out; 9 far/much; 10 than; 11 for; 12 more.",
        ]),
        ("Examination practice B", [
            "1 Jessica doesn't swim as well as Sarah.",
            "2 Mark is the same height as Tony.",
            "3 Brendan isn't as keen on sports as Jane is.",
            "4 The baby's temperature was getting higher and higher.",
            "5 It is not like Patrick to forget his appointments.",
            "6 The darker it got, the harder it was for us to see.",
            "7 None of the people I know cook as badly as Daniel.",
            "8 This was the biggest house I could find in the area.",
            "9 We were rather impressed by the children's performance.",
            "10 Jeremy is not so fast a runner as Jonathan.",
        ]),
        ("Words easily confused A to H", [
            "A (1-5): arise; raised; rises; rise; lift.",
            "B (1-4): grown; born; bringing up; grows up, become.",
            "C (1-6): read; educated; instructing; study, learn; teach; instructed, read.",
            "D (1-7): behaviour; mood; attitude; manners; manner; temper; manner.",
            "E (1-4): aware; familiar with; familiar to; accustomed.",
            "F (1-6): routine; trend; custom; habit; fashion; fashions.",
            "G (1-4): normal, common; regular; ordinary, usual; common.",
            "H (1-6): willing; keen; eager; enthusiastic/keen; interested; enthusiastic.",
        ]),
        ("Derivatives", [
            "1 fatal, icy, angry, numerous; 2 additional; 3 delightful, sunny, rainy, luckily; 4 monthly, financially, hopeless; 5 daily, cautiously; 6 parenthood, childless; 7 friendly, intentionally; 8 adventurous, poisonous.",
        ]),
        ("Examination practice A", [
            "1 D (bring up); 2 D (usual); 3 A (in fact); 4 C (behaviour); 5 D (aware); 6 C (common); 7 B (far); 8 D (willing); 9 C (from); 10 B (routine); 11 B (as); 12 C (teaches).",
        ]),
        ("Examination practice B", [
            "1 essential; 2 healthy; 3 childhood; 4 traditional; 5 ambitious; 6 artificial; 7 painful; 8 beneficial; 9 costly; 10 anxiously.",
        ]),
    ]),
    ("Unit 4 printed page 36", [
        ("Prepositional phrases A", [
            "for hire/rent; at least; in the first place; on schedule; for a change; on the move.",
            "for sure/certain; by post/air mail; on an excursion; by accident; in other words; at once.",
            "on board; in short; on one's own; for instance; on a trip/tour; in private.",
            "in public; in cash; by chance; by cheque; in a good/bad mood.",
        ]),
        ("Prepositional phrases B", [
            "1 without fail; 2 at random; 3 on the market; 4 in a state of shock; 5 at a loss; 6 in progress; 7 under the weather; 8 in sight; 9 under age; 10 under a lot of pressure; 11 on approval; 12 at the sight; 13 away on business.",
        ]),
        ("Prepositional phrases C", [
            "1 at heart; 2 for granted; 3 in order; 4 at a glance; 5 on the road; 6 on arrival; 7 in some respects; 8 in common.",
        ]),
    ]),
]

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.62)
section.bottom_margin = Inches(0.65)
section.left_margin = Inches(0.72)
section.right_margin = Inches(0.72)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Arial"
normal._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
normal.font.size = Pt(10)
normal.font.color.rgb = RGBColor(43, 50, 59)
normal.paragraph_format.space_after = Pt(3)
normal.paragraph_format.line_spacing = 1.05

title_style = styles["Title"]
title_style.font.name = "Arial"
title_style._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
title_style._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
title_style.font.size = Pt(25)
title_style.font.bold = True
title_style.font.color.rgb = RGBColor(0, 0, 0)
title_style.paragraph_format.space_after = Pt(3)

for name, size, color in [
    ("Heading 1", 17, RGBColor(23, 45, 74)),
    ("Heading 2", 11.5, RGBColor(190, 76, 47)),
]:
    st = styles[name]
    st.font.name = "Arial"
    st._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    st._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = color
    st.paragraph_format.space_before = Pt(8 if name == "Heading 2" else 0)
    st.paragraph_format.space_after = Pt(3)
    st.paragraph_format.keep_with_next = True

p = doc.add_paragraph(style="Title")
p.add_run("Відповіді до практичних завдань")
sub = doc.add_paragraph()
sub.paragraph_format.space_after = Pt(8)
r = sub.add_run("Use of English B2 E Moutsou друковані сторінки 6 36")
r.bold = True
r.font.size = Pt(11)
r.font.color.rgb = RGBColor(91, 102, 115)

intro = doc.add_paragraph(
    "Наведено лише відповіді до практичних вправ. Пояснення правил і навчальні приклади пропущено. "
    "Перші практичні вправи починаються на друкованій сторінці 6; для завдань із кількома допустимими "
    "формами вказано варіанти відповіді."
)
intro.paragraph_format.space_after = Pt(10)

for unit_index, (unit_title, blocks) in enumerate(units):
    if unit_index:
        doc.add_page_break()
    doc.add_heading(unit_title, level=1)
    for block_title, answers in blocks:
        doc.add_heading(block_title, level=2)
        for answer in answers:
            para = doc.add_paragraph()
            para.paragraph_format.keep_together = True
            para.paragraph_format.left_indent = Inches(0.05)
            para.add_run(answer)

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
footer.paragraph_format.space_before = Pt(0)
run = footer.add_run("Use of English B2  ·  ")
run.font.name = "Arial"
run.font.size = Pt(8)
run.font.color.rgb = RGBColor(120, 128, 138)
field = OxmlElement("w:fldSimple")
field.set(qn("w:instr"), "PAGE")
footer._p.append(field)

doc.core_properties.title = "Відповіді до практичних завдань Use of English B2"
doc.core_properties.subject = "Вправи з друкованих сторінок 6-36"
doc.core_properties.author = ""
doc.save(OUT)
print(OUT)
