# -*- coding: utf-8 -*-
"""Arabic for text that lives in scripts and stylesheets, not in the page body."""

# slide names in the deck's navigation dots
TITLES = {
 "Title": "العنوان", "Welcome": "ترحيب", "Your manual tasks": "مهامك اليدوية", "Three-day roadmap": "خطة الأيام الثلاثة",
 "MAP pre-test": "اختبار MAP القبلي", "01 · Asking": "01 · طرح الأسئلة", "Two ways Claude answers": "طريقتان يجيب بهما Claude",
 "L1.1 · Did it search?": "L1.1 · هل بحث؟", "Describe &amp; draw": "صِف وارسم", "Describe & draw": "صِف وارسم", "The shape": "الشكل", "The segue": "الانتقال",
 "02 · The framework": "02 · الإطار", "The framework image": "صورة الإطار", "The four parts": "الأجزاء الأربعة",
 "Source = your files": "المصدر = ملفاتك", "Weak vs strong": "ضعيف مقابل قوي", "L1.2 · Rewrite a weak prompt": "L1.2 · أصلح طلباً ضعيفاً",
 "Break": "استراحة", "03 · Your files": "03 · ملفاتك", "What you can upload": "ما يمكنك رفعه", "Always check": "تحقق دائماً",
 "L1.3 · PDF": "L1.3 · ملف PDF", "L1.4 · Excel": "L1.4 · ملف Excel", "L1.5 · Screenshot": "L1.5 · لقطة شاشة",
 "04 · Get work back": "04 · استلم العمل", "Artifacts vs files": "Artifacts والملفات", "L1.6 · Calculator": "L1.6 · حاسبة",
 "L1.7 · Dashboard": "L1.7 · لوحة بيانات", "L1.8 · Slide deck": "L1.8 · عرض تقديمي", "L1.9 · Word file": "L1.9 · ملف Word",
 "Wrap": "الختام", "Implementation hour": "ساعة التطبيق العملي", "End": "النهاية",
 "Recap": "مراجعة", "Carried over from Day 1": "منقول من اليوم 1", "01 · Voice": "01 · الصوت", "Dictation vs voice": "الإملاء والمحادثة الصوتية",
 "L2.1 · Voice": "L2.1 · الصوت", "02 · Connectors": "02 · الموصلات", "What connectors do": "ما تفعله الموصلات", "Your accounts": "حساباتكم",
 "03 · Memory": "03 · الذاكرة", "Three ways Claude remembers": "ثلاث طرق يتذكر بها Claude", "Good preferences": "تفضيلات جيدة",
 "L2.2 · Memory": "L2.2 · الذاكرة", "04 · Projects": "04 · المشاريع", "What a Project is": "ما هو المشروع", "Good instructions": "تعليمات جيدة",
 "L2.3 · Project": "L2.3 · المشروع", "05 · Skills": "05 · المهارات", "What a skill is": "ما هي المهارة", "Inside a skill": "داخل المهارة",
 "L2.4 · Write a skill": "L2.4 · اكتب مهارة", "Finding skills": "إيجاد المهارات", "L2.5 · Find a skill": "L2.5 · ابحث عن مهارة",
 "06 · Scheduled": "06 · المهام المجدولة", "Scheduled tasks": "المهام المجدولة", "L2.6 · Schedule it": "L2.6 · جدولها",
 "07 · Together": "07 · كل شيء معاً", "L2.7 · Start to finish": "L2.7 · من البداية إلى النهاية",
 "The day at a glance": "اليوم في لمحة", "MAP post-test": "اختبار MAP البعدي", "01 · The brief": "01 · المطلوب", "One package": "حزمة واحدة",
 "Pairs and scenarios": "الفرق والسيناريوهات", "Builder and checker": "المنفّذ والمدقّق", "What good looks like": "كيف يبدو العمل الجيد",
 "C3.1 · Plan": "C3.1 · التخطيط", "02 · Build": "02 · البناء", "C3.2 · Brief": "C3.2 · الموجز", "C3.3 · Dashboard": "C3.3 · لوحة البيانات",
 "C3.4 · Deck": "C3.4 · العرض", "C3.5 · Comms": "C3.5 · التواصل", "C3.6 · Reusable": "C3.6 · قابل للتكرار", "03 · Present": "03 · العرض",
 "C3.7 · Present": "C3.7 · العرض",
}

# lab option chips. The English value stays the internal id, so progress is shared between the two languages.
OPTIONS = {
 "HR": "الموارد البشرية", "Finance": "المالية", "BD": "تطوير الأعمال", "Engineering": "الهندسة", "Admin": "الإدارة",
 "Property summary": "ملخص العقارات", "Lease pricing": "تسعير الإيجار", "Bid pricing": "تسعير العطاءات",
 "Minutes to actions": "محضر إلى إجراءات", "Tenant notice": "إشعار المستأجرين", "Variance explainer": "شرح الانحرافات",
 "Own": "مهمتي", "A skill": "مهارة", "A Project": "مشروع",
}
SAME_OPTIONS = r"^([A-Z]+-\d|S\d)$"        # HR-1, S3 ... shown as they are
SLOTS = {"week 1": "الأسبوع 1", "weeks 2 to 3": "الأسبوعان 2 و3", "week 4": "الأسبوع 4"}

DECK_JS = [
 ("?'Laser ON':'Laser off'", "?'المؤشر مفعّل':'المؤشر متوقف'"),
 ("?'Sound ON':'Sound OFF'", "?'الصوت مفعّل':'الصوت متوقف'"),
 ("?'Correct':'Not quite'", "?'صحيح':'ليس تماماً'"),
 ("?'Hide the shape':'Show the shape'", "?'إخفاء الشكل':'إظهار الشكل'"),
 ("b.textContent='Show the shape'", "b.textContent='إظهار الشكل'"),
 ("<p>No notes for this slide.</p>", "<p>لا توجد ملاحظات لهذه الشريحة.</p>"),
 (r"'Checklist \u00b7 slide '+(idx+1)+' of '+total", r"'قائمة التحقق \u00b7 الشريحة '+(idx+1)+' من '+total"),
 ("'Time is up · ':'Back at '", "'انتهى الوقت · ':'نعود الساعة '"),
 ("'Break is over'", "'انتهت الاستراحة'"),
 ("min+(min===1?' minute':' minutes')", "'استراحة '+(min===1?'دقيقة واحدة':min===2?'دقيقتين':min+(min<=10?' دقائق':' دقيقة'))"),
 ("'Break extended'", "'تم تمديد الاستراحة'"),
]

LAB_JS = [
 ("Open Claude \\u2197", "افتح Claude \\u2196"), ("${esc(s.link.label)} \\u2197", "${esc(s.link.label)} \\u2196"),
 ("Pick ${s.choose.multi}. Picked: ", "اختر ${s.choose.multi}. اخترت: "),
 ("<span>Download<small>", "<span>تنزيل<small>"),
 ("Stuck? Reveal a suggested prompt", "هل تحتاج إلى مساعدة؟ اعرض طلباً مقترحاً"),
 ('data-an-go="${i}">Check</button>', 'data-an-go="${i}">تحقق</button>'),
 ("Do the step above first.", "نفّذ الخطوة السابقة أولاً."),
 ("'Task '+(cur+1)+' \\u00b7 '", "'المهمة '+(cur+1)+' \\u00b7 '"),
 ("</span> Task ${cur+1} of ${TASKS.length}</div>", "</span> المهمة ${cur+1} من ${TASKS.length}</div>"),
 (">Done looks like</div>", ">علامة الإنجاز</div>"), ("Stretch \\u00b7 finished early?", "تحدٍّ إضافي \\u00b7 هل انتهيت مبكراً؟"),
 ("Paste your Claude result (or a note on how it went)", "الصق نتيجتك من Claude (أو ملاحظة عن سير العمل)"),
 ("Optional. Saves to your browser so you can review it later.", "اختياري. يُحفظ في متصفحك لتراجعه لاحقاً."),
 ("'Saved \\u2713':'Mark task done'", "'تم الحفظ \\u2713':'تحديد المهمة كمنجزة'"), ("\\u2713 Captured", "\\u2713 تم التسجيل"),
 ("\\u2039 Previous</button>", "\\u2039 السابق</button>"), ("Next task \\u203a</button>", "المهمة التالية \\u203a</button>"),
 ("done+' of '+TASKS.length+' done'", "'اكتمل '+done+' من '+TASKS.length"),
 ("[['Goal','lwG'],['Context','lwC'],['Source','lwS'],['Expectations','lwE']]",
  "[['الهدف','lwG'],['السياق','lwC'],['المصدر','lwS'],['التوقعات','lwE']]"),
 ("copied \\u2713. Now paste it into Claude", "تم النسخ \\u2713. الصقه الآن في Claude"),
 ("Clear all your answers and notes for this day?", "هل تريد مسح كل إجاباتك وملاحظاتك لهذا اليوم؟"),
 # option chips: show the Arabic label, keep the English id
 ("data-multi=\"${s.choose.multi||0}\">${esc(o)}</button>", "data-multi=\"${s.choose.multi||0}\">${esc(LBL[o]||o)}</button>"),
 ("(det[o]||o)).join('; ')", "(det[o]||LBL[o]||o)).join('؛ ')"),
 # answer checks: accept Arabic digits, separators, month names and letters
 ("function norm(v,k){v=String(v);",
  "function norm(v,k){v=String(v).replace(/[\\u0660-\\u0669]/g,d=>d.charCodeAt(0)-0x0660).replace(/[\\u06f0-\\u06f9]/g,d=>d.charCodeAt(0)-0x06f0)"
  ".replace(/\\u066b/g,'.').replace(/[\\u066c\\u060c]/g,'').replace(/د\\.?\\s*ك\\.?/g,'');"),
 ("const MON={jan:1,", "const MON={'يناير':1,'فبراير':2,'مارس':3,'أبريل':4,'ابريل':4,'مايو':5,'يونيو':6,'يوليو':7,'أغسطس':8,'اغسطس':8,'سبتمبر':9,'أكتوبر':10,'اكتوبر':10,'نوفمبر':11,'ديسمبر':12,'تموز':7,jan:1,"),
 ("return v.toLowerCase().replace(/[^a-z0-9]/g,'');}", "return v.toLowerCase().replace(/[^a-z0-9\\u0621-\\u063a\\u0641-\\u064a]/g,'');}"),
]
# Arabic text answers accepted as well as the English ones: {English normalised: [Arabic]}
TEXT_ANSWERS = {"growthopportunities": ["فرص النمو", "فرصة النمو", "النمو"]}

BUILDER = [
 ("Goal · what response do you want?", "الهدف · ما الإجابة التي تريدها؟"),
 ("e.g. A one-page summary of the attached report", "مثال: ملخص من صفحة واحدة للتقرير المرفق"),
 ("Context · why, and who is involved?", "السياق · لماذا، ومن المعنيّ؟"),
 ("e.g. I brief the operations director on Sunday", "مثال: سأقدم إحاطة لمدير العمليات يوم الأحد"),
 ("Source · which file, text or sample?", "المصدر · أي ملف أو نص أو نموذج؟"),
 ("e.g. The text I paste below", "مثال: النص الذي ألصقه أدناه"),
 ("Expectations · format, length, tone, file type", "التوقعات · الشكل والطول والأسلوب ونوع الملف"),
 ("e.g. 5 bullet points, plain English, under 150 words", "مثال: 5 نقاط، لغة عربية واضحة، أقل من 150 كلمة"),
 (">Assemble<", ">تجميع<"), (">Copy<", ">نسخ<"),
 ("Your assembled prompt appears here. Edit it freely.", "يظهر طلبك المجمّع هنا. عدّله كما تشاء."),
]

# CSS content strings (both spellings of the escapes appear in the built pages)
CSS_CONTENT = {
 "tap to copy": "اضغط للنسخ", "copied \\2713": "\\2713  تم النسخ", "\\2398  Tap to copy": "\\2398  اضغط للنسخ",
 "\\2713  Copied. Now paste it into Claude": "\\2713  تم النسخ. الصقه الآن في Claude", "\\2713  Copied": "\\2713  تم النسخ",
 "tap to assign": "اضغط للتعيين", " · normal": " · طبيعي", "safe": "آمن",
}
