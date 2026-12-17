# -*- coding: utf-8 -*-
"""Cohort 4 MAP test: the single source for the portal surveys (PRE and POST) and the instructor key.

30 scored questions in the established Alshaya format: Part 1 ten true/false, Part 2 eleven multiple choice,
Part 3 nine work scenarios. 16 questions are unchanged from cohort 3 (same ids, comparable across cohorts);
14 are new because cohort 4 no longer teaches CTFT, Gamma, prompt libraries, LLM basics or few-shot prompting.
Every answer is taught in the cohort 4 slides, notes or labs (see "where").
"""

COHORT = "ALSHA-Dec/Dec-26"
PROGRAM = "AI in Workflow for Professionals"

def opts(*pairs):
    return [{"id": f"opt_{i+1}", "value": "abcd"[i], "label": {"en": en, "ar": ar}} for i, (en, ar) in enumerate(pairs)]

# each: id, type, en, ar, answer, concept, where, options (select only), old (cohort 3 wording, if changed)
Q = [
# ---------------------------------------------------------------- Part 1: true / false
dict(id="q4_tf1", type="boolean", answer=True, concept="Claude decides when to search", where="Day 1 · Two ways Claude answers, L1.1",
     en="1. Claude decides by itself whether to search the web before it answers a question.",
     ar="1. يقرّر Claude بنفسه ما إذا كان سيبحث في الإنترنت قبل أن يجيب عن السؤال.",
     old="1. An AI language model writes its answer by predicting one word at a time, based on patterns in language. (TRUE)"),
dict(id="q_tf2", type="boolean", answer=False, concept="Refine in the same chat", where="Day 1 · L1.6, L1.7 ask for one change",
     en="2. When an AI draft is nearly right, the best step is to open a new chat and write the prompt again from the start.",
     ar="2. عندما تكون المسودة التي أنتجها الذكاء الاصطناعي قريبة من المطلوب، فإن أفضل خطوة هي فتح محادثة جديدة وكتابة الأمر (Prompt) من البداية."),
dict(id="q_tf3", type="boolean", answer=False, concept="Confidential data", where="Day 1 · What you can give Claude (sample files only, company rules)",
     en="3. Tenant records and contract terms are safe to paste into a public AI tool if you delete the chat afterwards.",
     ar="3. يمكن لصق سجلات المستأجرين وبنود العقود بأمان في أداة ذكاء اصطناعي عامة إذا حذفت المحادثة بعد ذلك."),
dict(id="q4_tf4", type="boolean", answer=True, concept="Screenshots as Source", where="Day 1 · L1.5 Read a screenshot",
     en="4. Claude can read a table in a screenshot, so you do not need to retype it.",
     ar="4. يستطيع Claude قراءة جدول موجود في لقطة شاشة، فلا تحتاج إلى إعادة كتابته.",
     old="4. Giving an AI tool a sample of the style you want, before you make your request, is called few-shot prompting. (TRUE)"),
dict(id="q_tf4", type="boolean", answer=False, concept="Judgment stays human", where="Day 2 · Project instructions: mark causes 'to confirm'",
     en="5. An AI tool can judge whether a financial result is good or bad for your company.",
     ar="5. تستطيع أداة الذكاء الاصطناعي أن تحكم على ما إذا كانت نتيجة مالية معيّنة جيدة أم سيئة لشركتك."),
dict(id="q4_tf6", type="boolean", answer=False, concept="Check every file", where="Day 1 · L1.8 check two numbers, edit one slide",
     en="6. When Claude creates a PowerPoint file for you, it is ready to present without any checks.",
     ar="6. عندما ينشئ Claude ملف PowerPoint لك، يكون جاهزاً للعرض دون أي مراجعة.",
     old="6. A file exported from an AI presentation tool into PowerPoint can arrive with different spacing and fonts. (TRUE)"),
dict(id="q_tf8", type="boolean", answer=True, concept="AI with spreadsheets", where="Day 1 · L1.4, L1.7",
     en="7. An AI tool can find patterns and unusual values in a spreadsheet.",
     ar="7. تستطيع أداة الذكاء الاصطناعي اكتشاف الأنماط والقيم غير المعتادة في جدول البيانات."),
dict(id="q_tf9", type="boolean", answer=False, concept="Ask for the shape you need", where="Day 1 · Expectations; L1.3 summary prompt",
     en="8. Asking an AI tool to \"summarise this\" gives you a more useful result than describing the shape of summary you need.",
     ar="8. الاكتفاء بطلب «لخّص هذا» من أداة الذكاء الاصطناعي يعطيك نتيجة أكثر فائدة من وصف شكل الملخص الذي تحتاجه."),
dict(id="q_tf6", type="boolean", answer=True, concept="Skills transfer across tools", where="Day 1 · Welcome; framework slide",
     en="9. Prompting skill learned in one AI tool carries over to other AI tools.",
     ar="9. مهارة كتابة الأوامر (Prompting) التي تتعلّمها في أداة ذكاء اصطناعي واحدة يمكنك تطبيقها في أدوات الذكاء الاصطناعي الأخرى."),
dict(id="q4_tf10", type="boolean", answer=True, concept="Projects", where="Day 2 · A Project is a workspace; L2.3",
     en="10. A Claude Project keeps your instructions and files together, so every chat inside it starts with them.",
     ar="10. يجمع المشروع (Project) في Claude تعليماتك وملفاتك معاً، فتبدأ كل محادثة داخله وهي تعرفها.",
     old="10. A prompt library is a store of the best answers that an AI tool has given you. (FALSE)"),
# ---------------------------------------------------------------- Part 2: multiple choice
dict(id="q4_mc1", type="select", answer="b", concept="The four parts", where="Day 1 · Four parts of a good prompt",
     en="11. In the prompt framework taught in this course, what are the four parts of a good prompt?",
     ar="11. في إطار كتابة الأوامر الذي تتعلّمه في هذه الدورة، ما الأجزاء الأربعة للأمر الجيد؟",
     options=opts(("Context, Task, Format, Tone", "Context, Task, Format, Tone (السياق، المهمة، التنسيق، النبرة)"),
                  ("Goal, Context, Source, Expectations", "Goal, Context, Source, Expectations (الهدف، السياق، المصدر، التوقعات)"),
                  ("Goal, Content, Style, Examples", "Goal, Content, Style, Examples (الهدف، المحتوى، الأسلوب، الأمثلة)"),
                  ("Purpose, Background, Materials, Evaluation", "Purpose, Background, Materials, Evaluation (الغرض، الخلفية، المواد، التقييم)")),
     old="11. In the prompting framework taught in this course, what do the letters CTFT stand for? (B: Context, Task, Format, Tone)"),
dict(id="q4_mc2", type="select", answer="c", concept="Context", where="Day 1 · The four parts, in plain words",
     en="12. In that framework, what does the Context part tell the AI?",
     ar="12. في هذا الإطار، ما الذي يخبر به جزءُ «السياق» (Context) أداةَ الذكاء الاصطناعي؟",
     options=opts(("Which file or sample it should use", "الملف أو العيّنة التي يجب أن تستخدمها"),
                  ("How long the answer should be and its format", "طول الإجابة وتنسيقها"),
                  ("Why you need the answer and who is involved", "سبب حاجتك إلى الإجابة ومَن المعنيّون بها"),
                  ("What response you want back from it", "الإجابة التي تريدها منها")),
     old="12. In the term \"large language model\", what does the word \"large\" describe? (D)"),
dict(id="q4_mc3", type="select", answer="d", concept="Summaries repeat mistakes", where="Day 1 · Always check; L1.3",
     en="13. You ask Claude to summarize a report that contains a wrong total. What will the summary most likely do?",
     ar="13. طلبت من Claude تلخيص تقرير يحتوي على مجموع خاطئ. ما الذي سيفعله الملخص على الأرجح؟",
     options=opts(("Correct the total quietly, without telling you about it", "يصحّح المجموع بهدوء دون أن يخبرك بذلك"),
                  ("Leave the total out of the summary", "يحذف المجموع من الملخص"),
                  ("Add a warning that the total looks wrong", "يضيف تحذيراً بأن المجموع يبدو خاطئاً"),
                  ("Repeat the wrong total as if it were true", "يكرّر المجموع الخاطئ كأنه صحيح")),
     old="13. What is the name for an AI tool stating a fact that is wrong while sounding confident? (C: Hallucination)"),
dict(id="q_mc3", type="select", answer="a", concept="What AI is strong at", where="Day 1 · Artifacts and files; L1.9",
     en="14. Which of these tasks is an AI tool strongest at?",
     ar="14. في أيٍّ من المهام التالية تكون أداة الذكاء الاصطناعي في أفضل حالاتها؟",
     options=opts(("Writing a first draft of a report", "كتابة المسودة الأولى لتقرير"),
                  ("Confirming a figure held in your company's private records", "التحقق من رقم موجود في السجلات الخاصة بشركتك"),
                  ("Making the final decision on a contract renewal", "اتخاذ القرار النهائي بشأن تجديد عقد"),
                  ("Correcting data that was already wrong before it reached you", "تصحيح بيانات كانت خاطئة أصلاً قبل أن تصل إليك"))),
dict(id="q4_mc4", type="select", answer="c", concept="Source", where="Day 1 · No connectors? Source is what you give it",
     en="15. Which part of a prompt tells the AI which file, text or sample to use?",
     ar="15. أي جزء من الأمر يخبر أداة الذكاء الاصطناعي بالملف أو النص أو العيّنة التي يجب أن تستخدمها؟",
     options=opts(("Goal", "الهدف (Goal)"), ("Context", "السياق (Context)"), ("Source", "المصدر (Source)"),
                  ("Expectations", "التوقعات (Expectations)")),
     old="15. Which part of a prompt states how long the answer should be and how it should be arranged? (C: Format)"),
dict(id="q4_mc5", type="select", answer="a", concept="Profile preferences", where="Day 2 · Three ways Claude remembers you; L2.2",
     en="16. Where do you save details that Claude should use in every chat, such as your role and the units you use?",
     ar="16. أين تحفظ التفاصيل التي يجب أن يستخدمها Claude في كل محادثة، مثل دورك الوظيفي والوحدات التي تستخدمها؟",
     options=opts(("In your profile preferences, in Settings", "في تفضيلاتك الشخصية في الإعدادات (Settings)"),
                  ("In a scheduled task that runs every day", "في مهمة مجدولة تعمل كل يوم"),
                  ("In the first message of every new chat you start", "في الرسالة الأولى من كل محادثة جديدة تبدؤها"),
                  ("In a skill file that you upload once", "في ملف مهارة (Skill) ترفعه مرة واحدة")),
     old="16. Before you send a document that an AI tool helped you write, which four things should you check? (A)"),
dict(id="q4_mc6", type="select", answer="b", concept="No connectors: give it the files", where="Day 1 · Source slide; Day 2 · Your accounts do not have connectors",
     en="17. Your Claude account has no email or Office connectors. How do you give Claude the information it needs for a task?",
     ar="17. لا يحتوي حسابك في Claude على موصّلات للبريد الإلكتروني أو Office. كيف تعطي Claude المعلومات التي يحتاجها لإنجاز مهمة؟",
     options=opts(("Ask it to search your company's shared drive for the file", "اطلب منه البحث عن الملف في المجلد المشترك لشركتك"),
                  ("Upload the file or paste the text into the chat", "ارفع الملف أو الصق النص في المحادثة"),
                  ("Describe the document to it from memory", "صِف له المستند من ذاكرتك"),
                  ("Wait until IT installs a connector for you", "انتظر حتى تثبّت إدارة تقنية المعلومات موصّلاً لك")),
     old="17. What does an MCP (Model Context Protocol) connector allow an AI assistant to do? (B)"),
dict(id="q4_mc7", type="select", answer="d", concept="Skills", where="Day 2 · Prompt, Project or skill?; L2.4",
     en="18. What is a skill in Claude?",
     ar="18. ما المقصود بالمهارة (Skill) في Claude؟",
     options=opts(("A saved chat that you can open again later to continue", "محادثة محفوظة يمكنك فتحها لاحقاً لمتابعتها"),
                  ("A browser add-on that makes Claude faster", "إضافة للمتصفح تجعل Claude أسرع"),
                  ("A score that shows how good your prompt is", "درجة تُظهر مدى جودة الأمر الذي كتبته"),
                  ("Saved step-by-step instructions for one recurring task", "تعليمات محفوظة خطوة بخطوة لمهمة واحدة متكررة")),
     old="18. What makes a saved prompt worth keeping in a prompt library? (D)"),
dict(id="q4_mc8", type="select", answer="b", concept="Artifacts", where="Day 1 · Two kinds of finished work; L1.6",
     en="19. You ask Claude for a pricing calculator that you can use again. What does it usually create?",
     ar="19. طلبت من Claude حاسبة أسعار يمكنك استخدامها مرة أخرى. ماذا ينشئ عادةً؟",
     options=opts(("A Word document that lists the formulas", "مستند Word يسرد المعادلات"),
                  ("An Artifact: an interactive tool next to the chat", "عنصراً تفاعلياً (Artifact): أداة تفاعلية بجانب المحادثة"),
                  ("A scheduled task that runs the numbers weekly", "مهمة مجدولة تحسب الأرقام كل أسبوع"),
                  ("A Project that keeps the formulas in its instructions", "مشروعاً (Project) يحفظ المعادلات ضمن تعليماته")),
     old="19. Which four things should a prompt for a presentation include? (B)"),
dict(id="q_mc7", type="select", answer="a", concept="AI drafts, you add judgment", where="Day 1 · L1.8; Day 3 · builder and checker",
     en="20. Which way of using AI to build a presentation was recommended in this course?",
     ar="20. ما الطريقة الموصى بها في هذه الدورة لاستخدام الذكاء الاصطناعي في إعداد عرض تقديمي؟",
     options=opts(("Let AI build the outline and first draft, then add your own numbers and judgment", "دع الذكاء الاصطناعي يُعدّ المخطط والمسودة الأولى، ثم أضف أرقامك وتقديرك الشخصي"),
                  ("Let AI build the finished deck, then present it without any changes", "دع الذكاء الاصطناعي يُعدّ العرض النهائي كاملاً، ثم قدّمه دون أي تعديل"),
                  ("Build the deck yourself, then ask AI to improve the design at the end", "أعدّ العرض بنفسك، ثم اطلب من الذكاء الاصطناعي تحسين التصميم في النهاية"),
                  ("Build half of the slides yourself and let AI build the other half", "أعدّ نصف الشرائح بنفسك، ودع الذكاء الاصطناعي يُعدّ النصف الآخر"))),
dict(id="q4_mc10", type="select", answer="c", concept="Scheduled tasks", where="Day 2 · Scheduled tasks; L2.6",
     en="21. Which job is a scheduled task in Claude best for?",
     ar="21. ما المهمة الأنسب لميزة المهام المجدولة (Scheduled tasks) في Claude؟",
     options=opts(("Sending payment reminders to tenants automatically", "إرسال تذكيرات الدفع إلى المستأجرين تلقائياً"),
                  ("Deleting old files from a shared folder each month", "حذف الملفات القديمة من مجلد مشترك كل شهر"),
                  ("A weekly brief on news in your field, with sources", "موجز أسبوعي لأخبار مجالك مع ذكر المصادر"),
                  ("Approving staff leave requests every Sunday", "اعتماد طلبات إجازات الموظفين كل يوم أحد")),
     old="21. When is PowerPoint still a better choice than an AI presentation tool? (C)"),
# ---------------------------------------------------------------- Part 3: work scenarios
dict(id="q4_sc1", type="select", answer="c", concept="Diagnosing a weak prompt", where="Day 1 · One request, two prompts; L1.2",
     en="22. You manage leasing. You ask an AI tool: \"Write something about the new parking policy.\" The answer is general and does not fit your building. What is the main reason?",
     ar="22. أنت مسؤول عن التأجير. طلبت من أداة ذكاء اصطناعي: «اكتب شيئاً عن سياسة المواقف الجديدة»، فجاءت الإجابة عامة ولا تناسب المبنى الذي تديره. ما السبب الرئيسي؟",
     options=opts(("The policy is too recent for the AI tool to know about it", "السياسة حديثة جداً، فلا تعرف عنها أداة الذكاء الاصطناعي شيئاً"),
                  ("The request should have been sent as a document, not as a chat message", "كان يجب إرسال الطلب كمستند وليس كرسالة في المحادثة"),
                  ("The prompt gave no context, no source and no expectations", "الأمر لم يتضمّن سياقاً ولا مصدراً ولا توقعات"),
                  ("The AI tool you used was the wrong one for this kind of task", "أداة الذكاء الاصطناعي المستخدمة غير مناسبة لهذا النوع من المهام")),
     old="22. Same stem. Correct option C read: \"The prompt gave no background, no structure and no tone\" (CTFT wording)."),
dict(id="q_sc2", type="select", answer="a", concept="Confidential data", where="Day 1 · Sample files only; at work follow data rules",
     en="23. Your manager asks you for a summary of a confidential supplier contract. What should you do first?",
     ar="23. طلب منك مديرك ملخصاً لعقد سرّي مع أحد الموردين. ما أول ما يجب أن تفعله؟",
     options=opts(("Ask your manager or IT which tools are approved before you upload anything", "اسأل مديرك أو إدارة تقنية المعلومات عن الأدوات المعتمدة قبل رفع أي شيء"),
                  ("Remove the supplier name, then paste the rest into a public AI tool", "احذف اسم المورّد، ثم الصق باقي العقد في أداة ذكاء اصطناعي عامة"),
                  ("Paste the contract into a public AI tool and delete the chat afterwards", "الصق العقد في أداة ذكاء اصطناعي عامة، واحذف المحادثة بعد ذلك"),
                  ("Summarise only the first ten pages, so that less of the contract is exposed", "لخّص الصفحات العشر الأولى فقط، حتى يُكشف جزء أقل من العقد"))),
dict(id="q_sc7", type="select", answer="b", concept="Connector approval", where="Day 2 · Your accounts do not have connectors (ask IT first)",
     en="24. A colleague suggests connecting an AI assistant directly to the company mail system, so that it can draft replies in place. What should happen first?",
     ar="24. اقترح أحد زملائك ربط مساعد ذكاء اصطناعي مباشرةً بنظام البريد الإلكتروني للشركة، حتى يتمكّن من صياغة الردود داخله. ما الذي يجب أن يحدث أولاً؟",
     options=opts(("Connect it for one department first, then review how it performs", "ربطه لإدارة واحدة أولاً، ثم مراجعة أدائه"),
                  ("Get approval from IT and your manager before anything is connected", "الحصول على موافقة إدارة تقنية المعلومات ومديرك قبل ربط أي شيء"),
                  ("Connect it with permission to read messages but not to send them", "ربطه مع منحه صلاحية قراءة الرسائل دون إرسالها"),
                  ("Ask the software provider to confirm that the connection is secure", "مطالبة مزوّد البرنامج بتأكيد أن الربط آمن"))),
dict(id="q_sc3", type="select", answer="d", concept="Verify the number yourself", where="Day 1 · Always check; L1.4",
     en="25. An AI tool reports that maintenance spending is 18 percent over budget. You want to put that figure in a report for the director. What should you do before you send the report?",
     ar="25. أفادت أداة ذكاء اصطناعي بأن مصروفات الصيانة تجاوزت الميزانية بنسبة 18%. تريد إدراج هذا الرقم في تقرير للمدير. ما الذي يجب أن تفعله قبل إرسال التقرير؟",
     options=opts(("Ask the AI tool to repeat the calculation in a new chat", "اطلب من أداة الذكاء الاصطناعي إعادة الحساب في محادثة جديدة"),
                  ("Ask the AI tool to show the same figure as a chart", "اطلب من أداة الذكاء الاصطناعي عرض الرقم نفسه في رسم بياني"),
                  ("Round the figure down, so that the report stays careful", "قرّب الرقم إلى الأدنى، حتى يبقى التقرير متحفّظاً"),
                  ("Recalculate the figure yourself from the source sheet", "أعد حساب الرقم بنفسك من جدول البيانات الأصلي"))),
dict(id="q_sc8", type="select", answer="a", concept="Ask it to show its working", where="Day 1 · L1.4 'Show me the rows you used'",
     en="26. You upload a maintenance log and ask one question. The AI tool gives you a count of open tickets that looks too low. What is the most useful next step?",
     ar="26. رفعت سجل الصيانة وطرحت سؤالاً واحداً، فأعطتك أداة الذكاء الاصطناعي عدداً لطلبات الصيانة المفتوحة يبدو أقل من الواقع. ما الخطوة التالية الأكثر فائدة؟",
     options=opts(("Ask it to list every figure it used and where each one came from", "اطلب منها سرد كل رقم استخدمته ومصدر كل رقم"),
                  ("Ask the same question again, worded differently", "اطرح السؤال نفسه مرة أخرى بصياغة مختلفة"),
                  ("Accept the number, because the tool read the whole sheet", "اقبل الرقم، لأن الأداة قرأت الجدول بالكامل"),
                  ("Ask it to show the same count as a chart", "اطلب منها عرض العدد نفسه في رسم بياني"))),
dict(id="q_sc4", type="select", answer="b", concept="Rewrite in the same chat", where="Day 1 · L1.6, L1.7 ask for one change; Day 2 · L2.7",
     en="27. You wrote a tenant notice with AI. The facts are correct, but it sounds cold and it is twice as long as you need. What is the most efficient next step?",
     ar="27. كتبت إشعاراً للمستأجرين باستخدام الذكاء الاصطناعي. المعلومات صحيحة، لكن الأسلوب جاف وطوله ضعف ما تحتاجه. ما الخطوة التالية الأكثر كفاءة؟",
     options=opts(("Write a new prompt in a new chat that includes the tone and the length", "اكتب أمراً جديداً في محادثة جديدة يتضمّن النبرة والطول"),
                  ("In the same conversation, ask for a warmer tone and half the length", "في المحادثة نفسها، اطلب نبرة أكثر ودّاً ونصف الطول"),
                  ("Edit the whole notice by hand until it is right", "عدّل الإشعار بالكامل يدوياً حتى يصبح مناسباً"),
                  ("Generate the notice again in a different AI tool", "أنشئ الإشعار مرة أخرى باستخدام أداة ذكاء اصطناعي مختلفة"))),
dict(id="q_sc5", type="select", answer="a", concept="A complete prompt", where="Day 1 · Four parts; L1.8",
     en="28. You need slides about a new maintenance request system. Which prompt is most likely to give you a usable first draft?",
     ar="28. تحتاج إلى شرائح عن نظام جديد لطلبات الصيانة. أي الأوامر التالية هو الأرجح أن يعطيك مسودة أولى قابلة للاستخدام؟",
     options=opts(("\"Create a 5-slide presentation for property managers about the new maintenance request system. Cover the problem, the new process, staff responsibilities and the launch date. Professional tone.\"", "«أنشئ عرضاً تقديمياً من 5 شرائح لمديري العقارات عن نظام طلبات الصيانة الجديد. غطِّ المشكلة، والإجراء الجديد، ومسؤوليات الموظفين، وتاريخ الإطلاق. بنبرة مهنية.»"),
                  ("\"Create a professional presentation for our property managers that explains the maintenance request system and the reasons we are changing it.\"", "«أنشئ عرضاً تقديمياً احترافياً لمديري العقارات لدينا يشرح نظام طلبات الصيانة وأسباب تغييره.»"),
                  ("\"Create a short, well-designed set of slides on maintenance requests for the management team, covering everything that they need to know.\"", "«أنشئ مجموعة شرائح قصيرة ومصمّمة بشكل جيد عن طلبات الصيانة لفريق الإدارة، تغطي كل ما يحتاجون إلى معرفته.»"),
                  ("\"Make a clear presentation about the new maintenance request system for the managers in our property team.\"", "«اصنع عرضاً تقديمياً واضحاً عن نظام طلبات الصيانة الجديد للمديرين في فريق العقارات لدينا.»"))),
dict(id="q_sc9", type="select", answer="d", concept="The decision stays human", where="Implementation hour · HR-1 candidate summary (manager decides)",
     en="29. You are screening twelve candidates for one role. Which use of an AI tool fits the method taught in this course?",
     ar="29. تعمل على فرز اثني عشر مرشحاً لوظيفة واحدة. أي استخدام لأداة الذكاء الاصطناعي يتوافق مع المنهجية التي تتعلّمها في هذه الدورة؟",
     options=opts(("Ask it to rank the candidates and invite the top three to interview", "اطلب منها ترتيب المرشحين ودعوة أفضل ثلاثة إلى المقابلة"),
                  ("Ask it to reject any candidate who does not meet every criterion", "اطلب منها رفض أي مرشح لا يستوفي جميع المعايير"),
                  ("Ask it to choose the strongest candidate and draft the offer letter", "اطلب منها اختيار أقوى مرشح وصياغة خطاب العرض الوظيفي"),
                  ("Ask it to summarise each candidate against your criteria, then decide yourself", "اطلب منها تلخيص ملف كل مرشح وفق معاييرك، ثم اتخذ القرار بنفسك"))),
dict(id="q_sc6", type="select", answer="c", concept="Order of work", where="Day 3 · builder and checker; C3.2 to C3.4",
     en="30. Your team must present findings to the operations director tomorrow. You have a spreadsheet of 200 rows and two hours. Which order of work fits the method taught in this course?",
     ar="30. يجب على فريقك عرض النتائج على مدير العمليات غداً، ولديك جدول بيانات من 200 صف وساعتان فقط. أي ترتيب للعمل يتوافق مع المنهجية التي تتعلّمها في هذه الدورة؟",
     options=opts(("Build the slides first, then ask AI to check whether the numbers are right", "أعدّ الشرائح أولاً، ثم اطلب من الذكاء الاصطناعي التحقق من صحة الأرقام"),
                  ("Ask AI every question in one long prompt, then copy the answer into the slides", "اطرح جميع الأسئلة على الذكاء الاصطناعي في أمر واحد طويل، ثم انسخ الإجابة إلى الشرائح"),
                  ("Ask AI one clear question at a time, verify the key numbers by hand, then build the slides", "اطرح على الذكاء الاصطناعي سؤالاً واضحاً واحداً في كل مرة، وتحقّق من الأرقام الرئيسية يدوياً، ثم أعدّ الشرائح"),
                  ("Clean the whole sheet by hand first, then let AI build the slides and use its figures", "نظّف الجدول بالكامل يدوياً أولاً، ثم دع الذكاء الاصطناعي يُعدّ الشرائح واستخدم أرقامه"))),
]
assert len(Q) == 30 and [q["type"] for q in Q].count("boolean") == 10

def key_line():
    return " · ".join(f"{i+1} {('TRUE' if q['answer'] else 'FALSE') if q['type']=='boolean' else q['answer']}" for i, q in enumerate(Q))

SECTIONS = [
 {"id": "s_1", "order": 0, "title": {"en": "Before you start", "ar": "قبل أن تبدأ"},
  "description": {"en": "Start with your full name and work email. We use them only to match your Day 1 and Day 3 sittings.",
                  "ar": "ابدأ بكتابة اسمك الكامل وبريدك الإلكتروني للعمل، فنحن نستخدمهما فقط للمطابقة بين محاولتك في اليوم الأول ومحاولتك في اليوم الثالث."}},
 {"id": "s_2", "order": 1, "title": {"en": "Part 1: True or false", "ar": "الجزء الأول: صواب أم خطأ"},
  "description": {"en": "Ten statements. Mark each one true or false. Aim for about four minutes on this part.",
                  "ar": "عشر عبارات. حدّد ما إذا كانت كل عبارة صحيحة أم خاطئة. خصّص نحو أربع دقائق لهذا الجزء."}},
 {"id": "s_3", "order": 2, "title": {"en": "Part 2: Multiple choice", "ar": "الجزء الثاني: اختيار من متعدد"},
  "description": {"en": "Eleven questions. Choose one answer for each. Aim for about ten minutes on this part.",
                  "ar": "أحد عشر سؤالاً. اختر إجابة واحدة لكل سؤال. خصّص نحو عشر دقائق لهذا الجزء."}},
 {"id": "s_4", "order": 3, "title": {"en": "Part 3: Work scenarios", "ar": "الجزء الثالث: مواقف عملية"},
  "description": {"en": "Nine short work situations. Choose the best answer for each. Aim for about fourteen minutes on this part.",
                  "ar": "تسعة مواقف عمل قصيرة. اختر أفضل إجابة لكل موقف. خصّص نحو أربع عشرة دقيقة لهذا الجزء."}},
]

HEAD = [
 {"id": "q_name", "type": "text", "required": True, "sectionId": "s_1",
  "label": {"en": "Your full name", "ar": "اسمك الكامل"}},
 {"id": "q_email", "type": "email", "required": True, "sectionId": "s_1",
  "label": {"en": "Your work email. We use it only to match your two sittings.",
            "ar": "بريدك الإلكتروني للعمل. نستخدمه فقط لمطابقة محاولتيك."}},
 {"id": "q_dept", "type": "text", "required": True, "sectionId": "s_1",
  "label": {"en": "Your department", "ar": "الإدارة التي تعمل بها"}},
 {"id": "q_intro", "type": "statement", "required": False, "sectionId": "s_1",
  "label": {"en": "This test has 30 scored questions and takes up to 30 minutes. Work alone, and do not use an AI tool or search. "
                  "If you are not sure, choose the answer you think is most likely; there is no penalty for a wrong answer. You take "
                  "this same test at the start of Day 1 and again on Day 3. It is not graded: it shows us how much you learned in the program.",
            "ar": "يتكوّن هذا الاختبار من 30 سؤالاً تُحتسب درجاتها، ويستغرق 30 دقيقة كحدٍّ أقصى. أجب بمفردك، ولا تستخدم أي أداة ذكاء اصطناعي "
                  "أو بحثاً. إذا لم تكن متأكداً، فاختر الإجابة التي تراها الأرجح، إذ لا تُخصم أي درجات على الإجابات الخاطئة. ستؤدّي هذا "
                  "الاختبار نفسه في بداية اليوم الأول ثم مرة أخرى في اليوم الثالث. لا يُقيَّم هذا الاختبار بدرجة نهائية، بل يوضّح لنا مقدار ما تعلّمته في البرنامج."}},
 {"id": "q_conf", "type": "scale", "required": True, "sectionId": "s_1",
  "label": {"en": "How confident do you feel about using an AI tool for your daily work tasks? 1 means not confident at all, 5 means very confident.",
            "ar": "ما مدى ثقتك في استخدام أداة ذكاء اصطناعي في مهام عملك اليومية؟ (1 تعني غير واثق إطلاقاً، و5 تعني واثق جداً)"},
  "scaleConfig": {"min": 1, "max": 5, "minLabel": {"en": "Not confident at all", "ar": "غير واثق إطلاقاً"},
                  "maxLabel": {"en": "Very confident", "ar": "واثق جداً"}}},
]

def survey_questions():
    out = []
    for q in HEAD:
        out.append(dict(q))
    for i, q in enumerate(Q):
        sec = "s_2" if i < 10 else ("s_3" if i < 21 else "s_4")
        item = {"id": q["id"], "type": q["type"], "required": True, "sectionId": sec,
                "label": {"en": q["en"], "ar": q["ar"]}}
        if q["type"] == "select":
            item["options"] = q["options"]; item["displayAs"] = "radio"
        out.append(item)
    for n, item in enumerate(out):
        item["order"] = n
    return out

def description(sitting):
    other = ("The POST sitting on Day 3 (Thu 24 Dec 2026, 1:00 PM, before the capstone) has the identical questions."
             if sitting == "PRE" else
             "The PRE sitting on Day 1 (Tue 22 Dec 2026, 1:10 PM, before teaching) has the identical questions.")
    when = ("PRE sitting: Day 1, Tue 22 Dec 2026, 1:10 PM, before teaching." if sitting == "PRE" else
            "POST sitting: Day 3, Thu 24 Dec 2026, 1:00 PM, before the capstone.")
    return (f"MAP test for CODED × Alshaya Property Development Co. and Al-Injaz Contracting Company, \"{PROGRAM}\", cohort 4 "
            f"({COHORT}), CODED Campus. Day 1 (Tue 22 Dec): Chat. Day 2 (Wed 23 Dec): Beyond chat. Day 3 (Thu 24 Dec): Capstone. "
            f"{when} {other} Intake: name, work email, department, one confidence rating (never scored). "
            "Knowledge: 30 questions (Part 1: 10 true/false, Part 2: 11 multiple choice, Part 3: 9 work scenarios). "
            "30 minutes. Not graded. Answer key: " + key_line() + ".")
