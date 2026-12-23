# -*- coding: utf-8 -*-
"""Finished results of L1.8 and L1.9, for trainees who missed them (Day 2 lab tasks 9 and 10).
English and Arabic, all fictional. Needs python-docx and python-pptx. Run from anywhere.
The deck deliberately leaves out the figures that carry planted faults in the report, so it gives no answers away."""
import pathlib
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pptx import Presentation
from pptx.util import Inches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
RED = "9E2233"
FOOT = {"en": "Sample document for training. Everything in it is fictional.", "ar": "مستند نموذجي للتدريب. كل ما فيه خيالي."}

# ------------------------------------------------------------------ L1.8 deck
DECK = {
"en": [
 ("Position: stable, with service under pressure", [
   "Two assets operating; [PROPERTY C] under construction", "40 open maintenance tickets, 11 older than 30 days",
   "Tenant complaints: 23 this month, 9 last month", "Three written tenant escalations, none answered yet"],
  "Start with the message: the portfolio is stable, but tenants are waiting too long. Source: report sections 2, 6 and 7."),
 ("Occupancy and income", [
   "[PROPERTY A]: 36 of 48 units let (75.0%)", "[PROPERTY B]: 56 of 62 units let (90.3%)",
   "Collection rate 96.2%, down from 98.1%", "Three leases at [PROPERTY A] expire within 90 days"],
  "Source: report section 3. Before you quote a rent total, add up the property figures yourself."),
 ("Costs", [
   "Maintenance: 62% of the annual budget spent in six months", "Utilities: up 14% on last year",
   "Marketing: KWD 47,000 unspent", "[PROPERTY C]: KWD 18,000 used of a KWD 25,000 contingency"],
  "Source: report sections 4 and 5. Maintenance is the line most likely to go over budget."),
 ("Risks", [
   "North lift at [PROPERTY B] failed four times this month", "Five units at [PROPERTY A] empty for more than nine months",
   "Collateral valuations are 27 months old", "Two contractors behind schedule"],
  "Source: report section 9."),
 ("Next steps", [
   "Reply in writing to all three tenant escalations", "Review [CONTRACTOR B] performance by 22 July 2026",
   "Decide the upper-floor leasing incentive by 31 July 2026", "Confirm the [PROPERTY C] handover date before anyone quotes it"],
  "Source: report sections 10 and 12. Check the handover date against the work still to do."),
],
"ar": [
 ("الموقف: مستقر مع ضغط على الخدمة", [
   "عقاران قيد التشغيل؛ و[العقار ج] قيد الإنشاء", "40 بلاغ صيانة مفتوحاً، منها 11 أقدم من 30 يوماً",
   "شكاوى المستأجرين: 23 هذا الشهر مقابل 9 في الشهر السابق", "ثلاثة تصعيدات كتابية من المستأجرين دون رد حتى الآن"],
  "ابدأ بالرسالة: المحفظة مستقرة، لكن المستأجرين ينتظرون طويلاً. المصدر: أقسام التقرير 2 و6 و7."),
 ("الإشغال والإيرادات", [
   "[العقار أ]: 36 وحدة مؤجرة من 48 (75.0%)", "[العقار ب]: 56 وحدة مؤجرة من 62 (90.3%)",
   "نسبة التحصيل 96.2% بعد أن كانت 98.1%", "ثلاثة عقود في [العقار أ] تنتهي خلال 90 يوماً"],
  "المصدر: القسم 3 من التقرير. قبل أن تذكر إجمالي الإيجارات، اجمع أرقام العقارات بنفسك."),
 ("التكاليف", [
   "الصيانة: أُنفق 62% من الميزانية السنوية في ستة أشهر", "الكهرباء والماء: ارتفاع 14% عن العام الماضي",
   "التسويق: 47,000 د.ك لم تُنفق", "[العقار ج]: استُخدم 18,000 د.ك من مخصص طوارئ قدره 25,000 د.ك"],
  "المصدر: القسمان 4 و5 من التقرير. الصيانة هي البند الأقرب إلى تجاوز الميزانية."),
 ("المخاطر", [
   "تعطل المصعد الشمالي في [العقار ب] أربع مرات هذا الشهر", "خمس وحدات في [العقار أ] شاغرة منذ أكثر من تسعة أشهر",
   "عمر تقييمات الضمانات 27 شهراً", "مقاولان متأخران عن الجدول"],
  "المصدر: القسم 9 من التقرير."),
 ("الخطوات التالية", [
   "الرد كتابياً على تصعيدات المستأجرين الثلاثة", "مراجعة أداء [المقاول ب] في موعد أقصاه 22 يوليو 2026",
   "اتخاذ قرار بشأن حافز الطابق العلوي في موعد أقصاه 31 يوليو 2026", "تأكيد تاريخ تسليم [العقار ج] قبل أن يذكره أحد"],
  "المصدر: القسمان 10 و12 من التقرير. راجع تاريخ التسليم مقابل العمل المتبقي."),
]}

def deck(lang, out):
    ar = lang == "ar"
    p = Presentation(); p.slide_width, p.slide_height = Inches(13.333), Inches(7.5)
    font = "Arial" if ar else "Calibri"
    def put(par, text, size, color, bold=False):
        r = par.add_run(); r.text = text; r.font.size = PPt(size); r.font.bold = bold
        r.font.color.rgb = PRGB.from_string(color); r.font.name = font
        rp = r._r.get_or_add_rPr()
        cs = rp.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}cs", {"typeface": font}); rp.append(cs)
        if ar:
            rp.set("lang", "ar-KW"); par._p.get_or_add_pPr().set("rtl", "1"); par.alignment = PP_ALIGN.RIGHT
    for n, (title, bullets, note) in enumerate(DECK[lang], 1):
        s = p.slides.add_slide(p.slide_layouts[1])                       # real title and body boxes, easy to edit
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, p.slide_width, Inches(.18))
        bar.fill.solid(); bar.fill.fore_color.rgb = PRGB.from_string(RED); bar.line.fill.background()
        t, b = s.shapes.title, s.placeholders[1]
        t.left, t.top, t.width, t.height = Inches(.8), Inches(.6), Inches(11.7), Inches(1.2)
        b.left, b.top, b.width, b.height = Inches(.8), Inches(2.1), Inches(11.7), Inches(4.2)
        t.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        t.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
        put(t.text_frame.paragraphs[0], title, 38, RED, True)
        for i, x in enumerate(bullets):
            par = b.text_frame.paragraphs[0] if i == 0 else b.text_frame.add_paragraph()
            par.space_after = PPt(14); put(par, x, 26, "222222")
            if ar: [par._p.get_or_add_pPr().set(k, v) for k, v in (("marL", "342900"), ("marR", "342900"), ("indent", "-342900"))]
        f = s.shapes.add_textbox(Inches(.8), Inches(6.8), Inches(11.7), Inches(.4)).text_frame
        put(f.paragraphs[0], FOOT[lang] + f"  ·  {n}", 12, "777777")
        s.notes_slide.notes_text_frame.text = note
    p.save(SITE / out)

# ------------------------------------------------------------------ L1.9 Word files: h heading, p text, b bullet, sign, page
PARK_EN = [("title", "Visitor parking: level B1 closed"), ("h", "When"), ("p", "5 to 12 January 2027"), ("h", "Why"), ("p", "Painting work on level B1"),
           ("h", "Where to park"), ("p", "Please use level B2."), ("p", "Thank you for your patience.")]
PARK_AR = [("title", "مواقف الزوار: الطابق B1 مغلق"), ("h", "الموعد"), ("p", "من 5 إلى 12 يناير 2027"), ("h", "السبب"), ("p", "أعمال دهان في الطابق B1"),
           ("h", "أين توقف سيارتك"), ("p", "يرجى استخدام الطابق B2."), ("p", "شكراً لتفهمكم.")]
DOCS = {
"hr": {"en": [("title", "Memo: working hours during Ramadan"), ("p", "To: all office staff\nFrom: Human Resources"),
   ("h", "Purpose"), ("p", "This memo confirms office working hours during the holy month of Ramadan."),
   ("h", "Office hours"), ("b", "Days: Sunday to Thursday"), ("b", "Time: 9:00 AM to 2:00 PM"),
   ("h", "Site teams"), ("p", "Site teams follow their project schedule. Please ask your project manager if you are not sure of your hours."),
   ("h", "What you need to do"), ("b", "Plan meetings between 9:00 AM and 2:00 PM."), ("b", "Tell your regular contacts about the new hours."),
   ("p", "Ramadan Kareem to you and your families."), ("p", "Human Resources")],
  "ar": [("title", "مذكرة: ساعات العمل في رمضان"), ("p", "إلى: كل موظفي المكاتب\nمن: الموارد البشرية"),
   ("h", "الغرض"), ("p", "تؤكد هذه المذكرة ساعات العمل في المكاتب خلال شهر رمضان المبارك."),
   ("h", "دوام المكاتب"), ("b", "الأيام: من الأحد إلى الخميس"), ("b", "الوقت: من 9:00 صباحاً إلى 2:00 ظهراً"),
   ("h", "فرق المواقع"), ("p", "تتبع فرق المواقع جدول مشاريعها. إذا لم تكن متأكداً من ساعات عملك، فاسأل مدير مشروعك."),
   ("h", "المطلوب منك"), ("b", "حدد الاجتماعات بين 9:00 صباحاً و2:00 ظهراً."), ("b", "أبلغ من تتعامل معهم بانتظام بالدوام الجديد."),
   ("p", "رمضان كريم لكم ولعائلاتكم."), ("p", "الموارد البشرية")]},
"finance": {"en": [("title", "Second reminder: overdue payment"), ("p", "Date: 16 December 2026\nTo: [TENANT A]\nUnit: G-04"),
   ("p", "Dear [TENANT A],"), ("p", "This is our second reminder. The payment below is now 45 days late."),
   ("table", [("Unit", "Amount", "Due date"), ("G-04", "KWD 4,250.000", "1 November 2026")]),
   ("p", "Please pay the full amount immediately. If you have already paid, please send us the payment receipt so we can update your account."),
   ("p", "If there is a reason for the delay, please contact the finance department in writing today."),
   ("p", "Yours sincerely,"), ("sign", "Name:\nFinance Department\nSignature:")],
  "ar": [("title", "تذكير ثانٍ: دفعة متأخرة"), ("p", "التاريخ: 16 ديسمبر 2026\nإلى: [المستأجر أ]\nالوحدة: G-04"),
   ("p", "السادة [المستأجر أ] المحترمين،"), ("p", "هذا هو تذكيرنا الثاني. الدفعة المبينة أدناه متأخرة الآن 45 يوماً."),
   ("table", [("الوحدة", "المبلغ", "تاريخ الاستحقاق"), ("G-04", "4,250.000 د.ك", "1 نوفمبر 2026")]),
   ("p", "يرجى دفع المبلغ كاملاً فوراً. وإذا سبق أن دفعتم، فيرجى إرسال إيصال الدفع حتى نحدّث حسابكم."),
   ("p", "إذا كان هناك سبب للتأخير، فيرجى التواصل مع الإدارة المالية كتابياً اليوم."),
   ("p", "وتفضلوا بقبول فائق الاحترام،"), ("sign", "الاسم:\nالإدارة المالية\nالتوقيع:")]},
"bd": {"en": [("title", "Leasing proposal: ground-floor coffee unit"), ("p", "Prepared for: [COFFEE BRAND]"),
   ("h", "The offer"), ("p", "We are pleased to offer you a ground-floor unit of 120 m2 for your coffee brand."),
   ("h", "Terms"), ("table", [("Item", "Term"), ("Area", "120 m2, ground floor"), ("Rent", "KWD 18.000 per m2 per month"),
      ("Monthly rent", "KWD 2,160.000 (120 x 18.000)"), ("Rent-free period", "3 months"), ("Lease length", "5 years")]),
   ("h", "Next steps"), ("b", "Visit the unit with our leasing team."), ("b", "Send us your comments on the terms."), ("b", "We prepare the draft lease for your review."),
   ("p", "Business Development")],
  "ar": [("title", "عرض تأجير: وحدة مقهى في الطابق الأرضي"), ("p", "مقدَّم إلى: [علامة القهوة]"),
   ("h", "العرض"), ("p", "يسرنا أن نعرض عليكم وحدة في الطابق الأرضي مساحتها 120 م² لعلامة القهوة الخاصة بكم."),
   ("h", "الشروط"), ("table", [("البند", "الشرط"), ("المساحة", "120 م²، الطابق الأرضي"), ("الإيجار", "18.000 د.ك لكل م² شهرياً"),
      ("الإيجار الشهري", "2,160.000 د.ك (120 × 18.000)"), ("فترة الإعفاء من الإيجار", "3 أشهر"), ("مدة العقد", "5 سنوات")]),
   ("h", "الخطوات التالية"), ("b", "زيارة الوحدة مع فريق التأجير."), ("b", "إرسال ملاحظاتكم على الشروط."), ("b", "نُعدّ مسودة العقد لمراجعتكم."),
   ("p", "تطوير الأعمال")]},
"engineering": {"en": [("title", "Method statement outline: north lift motor replacement"), ("p", "For: the contractor and the mall manager"),
   ("h", "1. Scope"), ("b", "Replace the motor of the north lift only."), ("b", "Work at night, for 3 nights."),
   ("h", "2. Sequence"), ("b", "Night 1: close the north lift, isolate the power, remove the old motor."), ("b", "Night 2: install and connect the new motor."), ("b", "Night 3: test the lift, clean the area, return the lift to service."),
   ("h", "3. Safety"), ("b", "Lock off the power before any work starts."), ("b", "Put barriers and signs at every lift door."), ("b", "Only trained lift technicians enter the shaft and machine room."),
   ("h", "4. Tenant notice"), ("p", "Tell tenants before the first night: the north lift will be closed during the night work."),
   ("h", "5. Sign-off"), ("table", [("Role", "Name", "Signature and date"), ("Contractor", "", ""), ("Facilities", "", ""), ("Mall manager", "", "")]),
   ("p", "The contractor must confirm the sequence and safety steps before work starts.")],
  "ar": [("title", "مخطط منهجية العمل: استبدال محرك المصعد الشمالي"), ("p", "إلى: المقاول ومدير المجمع"),
   ("h", "1. النطاق"), ("b", "استبدال محرك المصعد الشمالي فقط."), ("b", "العمل ليلاً لمدة 3 ليالٍ."),
   ("h", "2. تسلسل العمل"), ("b", "الليلة الأولى: إغلاق المصعد الشمالي وعزل الكهرباء وإزالة المحرك القديم."), ("b", "الليلة الثانية: تركيب المحرك الجديد وتوصيله."), ("b", "الليلة الثالثة: اختبار المصعد وتنظيف المنطقة وإعادته إلى الخدمة."),
   ("h", "3. السلامة"), ("b", "فصل الكهرباء وقفلها قبل بدء أي عمل."), ("b", "وضع حواجز ولافتات عند كل باب من أبواب المصعد."), ("b", "لا يدخل بئر المصعد وغرفة المحرك إلا فنيو مصاعد مدرَّبون."),
   ("h", "4. إشعار المستأجرين"), ("p", "إبلاغ المستأجرين قبل الليلة الأولى بأن المصعد الشمالي سيكون مغلقاً أثناء العمل الليلي."),
   ("h", "5. الاعتماد"), ("table", [("الجهة", "الاسم", "التوقيع والتاريخ"), ("المقاول", "", ""), ("المرافق", "", ""), ("مدير المجمع", "", "")]),
   ("p", "يجب أن يؤكد المقاول تسلسل العمل وخطوات السلامة قبل البدء.")]},
"admin": {"en": PARK_EN + [("lang", "ar")] + PARK_AR, "ar": PARK_AR + [("lang", "en")] + PARK_EN},
}

def doc(role, lang, out):
    d = Document(); sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    for m in ("left_margin", "right_margin"): setattr(sec, m, Cm(2.4))
    sec.top_margin = sec.bottom_margin = Cm(1.6 if role == "admin" else 2)
    big = role == "admin"; cur = [lang]
    def par(text, size=11.5, bold=False, color=None, style=None, after=6, where=None, center=False):
        p = (where or d).add_paragraph(style=style); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(0)
        style_run(p, text, size, bold, color)
        if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return p
    def style_run(p, text, size, bold, color):
        r = p.add_run(text); r.bold = bold; r.font.size = Pt(size); r.font.name = "Calibri"
        rp = r._r.get_or_add_rPr(); rp.rFonts.set(qn("w:cs"), "Arial")
        if color: r.font.color.rgb = RGBColor.from_string(color)
        z = OxmlElement("w:szCs"); z.set(qn("w:val"), str(int(size * 2))); rp.append(z)
        if bold: rp.append(OxmlElement("w:bCs"))
        if cur[0] == "ar":
            rp.append(OxmlElement("w:rtl")); pp = p._p.get_or_add_pPr()
            if pp.find(qn("w:bidi")) is None: pp.insert_element_before(OxmlElement("w:bidi"), "w:adjustRightInd", "w:spacing", "w:ind", "w:jc", "w:rPr")
    for kind, x in DOCS[role][lang]:
        if kind == "title": par(x, 28 if big else 20, True, RED, after=8 if big else 10, center=big)
        elif kind == "h":
            p = par(x, 17 if big else 13.5, True, "333333", style="Heading 2", after=2 if big else 3, center=big)
            if not big: p.paragraph_format.space_before = Pt(8)
        elif kind == "p": par(x, 17 if big else 11.5, after=6 if big else 7, center=big)
        elif kind == "b": par(x, style="List Bullet", after=3)
        elif kind == "sign": par("\n".join(l + (" ____________________" if l.endswith(":") else "") for l in x.split("\n")), after=6).paragraph_format.line_spacing = 1.8
        elif kind == "lang": cur[0] = x
        elif kind == "table":
            t = d.add_table(rows=0, cols=len(x[0])); t.style = "Table Grid"
            if cur[0] == "ar": t._tbl.tblPr.insert_element_before(OxmlElement("w:bidiVisual"), "w:tblStyleRowBandSize", "w:tblStyleColBandSize", "w:tblW", "w:jc", "w:tblLayout", "w:tblLook")
            for i, row in enumerate(x):
                cells = t.add_row().cells
                for c, v in zip(cells, row):
                    c.paragraphs[0].paragraph_format.space_before = c.paragraphs[0].paragraph_format.space_after = Pt(4)
                    style_run(c.paragraphs[0], v, 11, i == 0, None)
            d.add_paragraph().paragraph_format.space_after = Pt(2)
    cur[0] = lang; f = sec.footer.paragraphs[0]; style_run(f, FOOT[lang], 8.5, False, "777777")
    d.save(SITE / out)

if __name__ == "__main__":
    for lang, suf in (("en", ""), ("ar", "-ar")):
        deck(lang, f"alshaya-quarterly-report-deck{suf}.pptx")
        for role in DOCS: doc(role, lang, f"alshaya-word-example-{role}{suf}.docx")
    print("wrote 2 decks and", 2 * len(DOCS), "Word files")
