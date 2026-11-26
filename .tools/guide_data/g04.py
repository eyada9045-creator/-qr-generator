# Guide 4 - a WhatsApp code that opens a chat.
GUIDES = [
    {
        "slug": "whatsapp-qr-code",
        "gen": "whatsapp",
        "cat_en": "Messaging",
        "cat_ar": "المراسلة",
        "card_en": "Open a chat with your number, with a first message already written.",
        "card_ar": "افتح محادثة برقمك مع رسالة أولى مكتوبة مسبقًا.",
        "cta_en": "Open the WhatsApp generator",
        "cta_ar": "افتح مولّد واتساب",
        "read": 7,
        "qr": {
            "text": "https://wa.me/971501234567?text=Hi%2C%20I%27d%20like%20to%20book%20a%20table%20for%20four",
            "text_ar": "https://wa.me/971501234567?text=%D9%85%D8%B1%D8%AD%D8%A8%D9%8B%D8%A7%D8%8C%20%D8%A3%D9%88%D8%AF%20%D8%AD%D8%AC%D8%B2%20%D8%B7%D8%A7%D9%88%D9%84%D8%A9%20%D9%84%D8%A3%D8%B1%D8%A8%D8%B9%D8%A9%20%D8%A3%D8%B4%D8%AE%D8%A7%D8%B5",
            "alt_en": "A WhatsApp QR code that opens a chat with a booking request",
            "alt_ar": "رمز QR لواتساب يفتح محادثة مع طلب حجز",
            "cap_en": ("<strong>A working WhatsApp link, with a sample number.</strong> The code "
                       "opens a chat with the number <code>971501234567</code> and the message "
                       "already typed. Change the number and the message in the generator; the "
                       "structure stays the same."),
            "cap_ar": ("<strong>رابط واتساب عامل برقم تجريبي.</strong> يفتح الرمز محادثة مع الرقم "
                       "<code>971501234567</code> والرسالة مكتوبة مسبقًا. غيّر الرقم والرسالة في "
                       "المولّد، وتبقى البنية كما هي."),
        },
        "en": {
            "title": "WhatsApp QR code generator: open a chat with one scan",
            "desc": ("Make a code that opens a WhatsApp chat with your number and a first message "
                     "already written. Country codes, formatting and the mistakes to avoid."),
            "lede": ("A WhatsApp code saves the customer a step that loses sales: hunting for your "
                     "number, saving it, then finding you in a contact list. One scan opens the chat "
                     "with a message ready to send. The trick is the phone number format, and this "
                     "guide gets that right first time."),
            "body": """
    <h2 id="what-it-opens">What the code actually opens</h2>
    <p>The code holds an ordinary web address of the form <code>https://wa.me/971501234567</code>. Opening it on a phone launches WhatsApp if it is installed, or offers to install it if it is not. Because the address is a normal link, it also works when the customer scans it with a desktop browser or clicks it in an email.</p>
    <p>Add <code>?text=</code> with a URL-encoded message and the chat opens with that text already in the box. The customer can edit it before sending, and nothing is sent automatically &mdash; which is exactly what you want. A message that sends itself looks like spam and gets deleted.</p>

    <h2 id="number">Get the number format right</h2>
    <p>This is where most WhatsApp codes fail. The number must be the full international number with no plus sign, no leading zero, and no spaces, dashes or brackets:</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>Written as</th><th>Works?</th><th>Why</th></tr></thead>
        <tbody>
          <tr><td><code>971501234567</code></td><td>Yes</td><td>Country code, then the number without the local leading zero.</td></tr>
          <tr><td><code>+971 50 123 4567</code></td><td>No</td><td>Spaces and the plus sign break the link.</td></tr>
          <tr><td><code>00971501234567</code></td><td>No</td><td>Drop the <code>00</code>; the link already implies an international call.</td></tr>
          <tr><td><code>0501234567</code></td><td>No</td><td>Missing the country code; WhatsApp cannot guess the country.</td></tr>
        </tbody>
      </table>
    </div>
    <p>For a UAE mobile, <code>050 123 4567</code> becomes <code>971501234567</code>. For a UK mobile, <code>07700 900123</code> becomes <code>447700900123</code>. When in doubt, open WhatsApp, go to Settings, tap your own name and copy the number exactly as it appears there.</p>

    <h2 id="make-it">Make the code in four steps</h2>
    <ol>
      <li>Open the <a href="/#gen-whatsapp">WhatsApp generator</a>.</li>
      <li>Type the number in international digits only.</li>
      <li>Write the pre-filled message. Keep it to about one line: "Hi, I would like to book a table for four" is enough. It must be the first thing you can answer, not a paragraph.</li>
      <li>Download the PNG for the website and social posts, the SVG for print, or the PDF for a counter card.</li>
    </ol>
    <p>Scan it yourself before publishing. WhatsApp should show the chat with your business number and the message in the box; if it opens a blank chat, the number is wrong.</p>

    <h2 id="message">Writing the pre-filled message</h2>
    <ul>
      <li><strong>Give the customer words to send.</strong> An empty box is a small barrier; a half-written line is a prompt.</li>
      <li><strong>Ask for something specific.</strong> "Which service would you like?" produces a conversation. "Hi" produces nothing.</li>
      <li><strong>Do not promise an instant reply in the message.</strong> If nobody is watching the phone at 2 a.m., say the hours on the printed card instead.</li>
      <li><strong>Keep Arabic as Arabic.</strong> The generator encodes the text as UTF-8, so a message in Arabic arrives in Arabic rather than as symbols.</li>
    </ul>

    <h2 id="where">Where a WhatsApp code earns its place</h2>
    <p>A shop window, a delivery van, a receipt, a price list, a business card, the last page of a PDF invoice, a table tent that says "order on WhatsApp". Anywhere a customer would otherwise copy a number by hand.</p>
    <p>Two rules when you print: put the number in readable digits underneath the code, because some people prefer to type; and put your opening hours beside it, because a chat that goes unanswered for a day reads as a closed business.</p>

    <h2 id="mistakes">Common mistakes</h2>
    <ul>
      <li><strong>A landline number.</strong> wa.me only opens chats with numbers registered on WhatsApp. Test with a second phone before printing 500 cards.</li>
      <li><strong>Changing the number later.</strong> The code is static. If the number changes, the card is rubbish. Keep the number on a SIM you control.</li>
      <li><strong>Putting a personal number on a public poster.</strong> Use the WhatsApp Business number, and separate work from family.</li>
      <li><strong>A message that is too long.</strong> Long pre-filled text gets deleted before sending, and it makes the code denser for no benefit.</li>
      <li><strong>Assuming everyone has WhatsApp.</strong> Add "or call" beside it. In some markets WhatsApp is universal; in others it is not.</li>
    </ul>

    <h2 id="test">Test on both platforms</h2>
    <p>Open the code on an iPhone and on an Android, ideally with WhatsApp already installed on one and not on the other. Check three things: the chat opens with the right contact name, the message is in the box, and the back button returns to the page the customer was reading. If the code is in a shop window and the customer is not on your wifi, test on mobile data.</p>
""",
            "faq": [
                ("Is there a free WhatsApp QR code generator?",
                 "Yes. This one is free, needs no signup and adds no watermark, and it runs in your browser: the number and the pre-filled message never leave the page."),
                ("Does the customer need my number saved to open the chat?",
                 "No. The link opens a chat with your number directly, and WhatsApp offers to save the contact afterwards. That is the main advantage over printing a number."),
                ("Can I use the same code for a group?",
                 "Not with this link format. Group invites use a different address that WhatsApp generates from inside the app; use the plain text generator with an invite link if you need one."),
                ("What happens if the number is not on WhatsApp?",
                 "The page asks the visitor to invite that number to WhatsApp instead of opening a chat, which looks like a broken code. Check the number on a phone that does not have you saved before you print."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR لواتساب يفتح محادثة",
            "desc": "أنشئ رمزًا يفتح محادثة واتساب مع رقمك وبرسالة أولى مكتوبة مسبقًا: رموز الدول، وصياغة الرسالة، والأخطاء الشائعة التي تجعل المحادثة لا تفتح.",
            "lede": ("رمز واتساب يوفر على العميل خطوة تُفقدك مبيعات: البحث عن رقمك، ثم حفظه، ثم "
                     "العثور عليك وسط قائمة جهات الاتصال. مسحة واحدة تفتح المحادثة برسالة جاهزة "
                     "للإرسال. والمفتاح هو صيغة رقم الهاتف، وهذا الدليل يجعلها صحيحة من المرة الأولى."),
            "body": """
    <h2 id="what-it-opens">ما الذي يفتحه الرمز فعلًا</h2>
    <p>يحمل الرمز عنوان ويب عاديًا بالصيغة <code>https://wa.me/971501234567</code>. وفتحه على هاتف يشغّل واتساب إن كان مثبتًا، أو يعرض تثبيته إن لم يكن. ولأن العنوان رابط عادي فهو يعمل أيضًا حين يمسحه العميل بمتصفح حاسوب أو ينقر عليه في بريد إلكتروني.</p>
    <p>أضف <code>?text=</code> مع رسالة مُرمَّزة، فتُفتح المحادثة والنص في صندوق الكتابة. ويمكن للعميل تعديله قبل الإرسال، ولا يُرسل شيء تلقائيًا &mdash; وهذا هو المطلوب بالضبط. فالرسالة التي ترسل نفسها تبدو إزعاجًا فتُحذف.</p>

    <h2 id="number">اضبط صيغة الرقم</h2>
    <p>هنا تفشل معظم رموز واتساب. يجب أن يكون الرقم دوليًا كاملًا دون علامة زائد ودون صفر بادئ ودون مسافات أو شرطات أو أقواس:</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>كما يُكتب</th><th>يعمل؟</th><th>السبب</th></tr></thead>
        <tbody>
          <tr><td><code>971501234567</code></td><td>نعم</td><td>رمز الدولة ثم الرقم دون الصفر المحلي.</td></tr>
          <tr><td><code>+971 50 123 4567</code></td><td>لا</td><td>المسافات وعلامة الزائد تكسر الرابط.</td></tr>
          <tr><td><code>00971501234567</code></td><td>لا</td><td>احذف <code>00</code>؛ فالرابط يفترض الاتصال الدولي.</td></tr>
          <tr><td><code>0501234567</code></td><td>لا</td><td>رمز الدولة ناقص، وواتساب لا يخمّن البلد.</td></tr>
        </tbody>
      </table>
    </div>
    <p>فالجوال الإماراتي <code>050 123 4567</code> يصبح <code>971501234567</code>، والجوال البريطاني <code>07700 900123</code> يصبح <code>447700900123</code>. وعند الشك افتح واتساب، ثم الإعدادات، ثم اضغط اسمك، وانسخ الرقم كما يظهر هناك بالضبط.</p>

    <h2 id="make-it">أنشئ الرمز في أربع خطوات</h2>
    <ol>
      <li>افتح <a href="/?lang=ar#gen-whatsapp">مولّد واتساب</a>.</li>
      <li>اكتب الرقم بأرقام دولية فقط.</li>
      <li>اكتب الرسالة المسبقة. اجعلها نحو سطر واحد: «مرحبًا، أود حجز طاولة لأربعة أشخاص» تكفي. فيجب أن تكون أول ما تستطيع الرد عليه، لا فقرة كاملة.</li>
      <li>نزّل PNG للموقع ووسائل التواصل، أو SVG للطباعة، أو PDF لبطاقة على المنضدة.</li>
    </ol>
    <p>امسحه بنفسك قبل النشر. يجب أن يعرض واتساب المحادثة برقم عملك والرسالة في الصندوق؛ وإن فتح محادثة فارغة فالرقم خطأ.</p>

    <h2 id="message">كتابة الرسالة المسبقة</h2>
    <ul>
      <li><strong>أعطِ العميل كلامًا يرسله.</strong> الصندوق الفارغ حاجز صغير، والسطر نصف المكتوب دعوة.</li>
      <li><strong>اطلب شيئًا محددًا.</strong> «أي خدمة تريد؟» تصنع محادثة. «مرحبًا» لا تصنع شيئًا.</li>
      <li><strong>لا تعد بردّ فوري في الرسالة.</strong> فإن لم يكن أحد يراقب الهاتف في الثانية صباحًا فاكتب ساعات العمل على البطاقة.</li>
      <li><strong>اترك العربية عربية.</strong> يرمّز المولّد النص بترميز UTF-8، فتصل الرسالة العربية عربية لا رموزًا.</li>
    </ul>

    <h2 id="where">أين يستحق رمز واتساب مكانه</h2>
    <p>واجهة متجر، أو سيارة توصيل، أو إيصال، أو قائمة أسعار، أو بطاقة عمل، أو الصفحة الأخيرة من فاتورة PDF، أو حامل طاولة يقول «اطلب على واتساب». أي مكان كان العميل ينسخ فيه رقمًا بيده.</p>
    <p>وقاعدتان عند الطباعة: اكتب الرقم بأرقام مقروءة تحت الرمز، لأن بعض الناس يفضّلون الكتابة؛ واكتب ساعات عملك بجانبه، لأن محادثة بلا رد يومًا كاملًا تُقرأ كمحل مغلق.</p>

    <h2 id="mistakes">أخطاء شائعة</h2>
    <ul>
      <li><strong>رقم أرضي.</strong> لا يفتح wa.me محادثة إلا مع رقم مسجّل في واتساب. اختبر بهاتف ثانٍ قبل طباعة 500 بطاقة.</li>
      <li><strong>تغيير الرقم لاحقًا.</strong> الرمز ثابت. فإن تغيّر الرقم صارت البطاقة بلا قيمة. أبقِ الرقم على شريحة تملكها.</li>
      <li><strong>وضع رقم شخصي على ملصق عام.</strong> استخدم رقم واتساب للأعمال، وافصل العمل عن العائلة.</li>
      <li><strong>رسالة طويلة جدًا.</strong> النص المسبق الطويل يُحذف قبل الإرسال، ويجعل الرمز أكثف بلا فائدة.</li>
      <li><strong>افتراض أن الجميع يستخدم واتساب.</strong> أضف «أو اتصل» بجانبه. ففي بعض الأسواق واتساب عالمي، وفي غيرها لا.</li>
    </ul>

    <h2 id="test">اختبر على النظامين</h2>
    <p>افتح الرمز على آيفون وعلى أندرويد، وأفضلها أن يكون واتساب مثبتًا على أحدهما وغير مثبت على الآخر. تحقق من ثلاثة أمور: تُفتح المحادثة باسم جهة الاتصال الصحيح، والرسالة في الصندوق، وزر الرجوع يعيد العميل إلى الصفحة التي كان يقرأها. وإن كان الرمز في واجهة متجر والعميل ليس على شبكتك فاختبر على بيانات الهاتف.</p>
    <h2 id="digits-ar">أرقام عربية في الرابط</h2>
    <p>إن كانت لوحة مفاتيحك تكتب الأرقام العربية (٠١٢٣٤٥٦٧٨٩) فلن يعمل الرابط: يجب أن تكون الأرقام لاتينية (0123456789). فانسخ الرقم من إعدادات واتساب بدل كتابته، أو بدّل لغة لوحة المفاتيح مؤقتًا. والخطأ نفسه يحدث حين يُخزَّن الرقم بصفرين في البداية أو بمسافة بين المجموعات.</p>
    <p>وإن كان رقمك مسجّلًا في واتساب برمز دولة مختلف عن الذي تكتبه، فسيعرض الرابط رقمًا غير موجود. والقاعدة أن الرقم الظاهر في إعدادات واتساب هو الصحيح دائمًا، لا الرقم المحفوظ في دفتر العناوين.</p>
""",
            "faq": [
                ("هل يحتاج العميل إلى حفظ رقمي ليفتح المحادثة؟",
                 "لا. يفتح الرابط محادثة برقمك مباشرة، ويعرض واتساب حفظ جهة الاتصال بعدها. وهذه أهم ميزة على طباعة الرقم وحده."),
                ("هل أستطيع استخدام الرمز نفسه لمجموعة؟",
                 "لا بهذه الصيغة. فدعوات المجموعات تستخدم عنوانًا مختلفًا يولّده واتساب من داخل التطبيق؛ استخدم مولّد النص العادي مع رابط الدعوة إن احتجت."),
                ("ماذا يحدث إن لم يكن الرقم مسجّلًا في واتساب؟",
                 "تعرض الصفحة دعوة لإضافة الرقم إلى واتساب بدل فتح محادثة، وهذا يبدو كرمز معطّل. تحقق من الرقم على هاتف لا يحفظك قبل الطباعة."),
            ],
        },
    },
]
