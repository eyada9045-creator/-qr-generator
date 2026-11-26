# Guide 8 - a QR code for a PDF or a file.
GUIDES = [
    {
        "slug": "pdf-file-qr-code",
        "gen": "document",
        "cat_en": "Files",
        "cat_ar": "الملفات",
        "card_en": "Share a price list, a form or a brochure without handing over paper.",
        "card_ar": "شارك قائمة أسعار أو نموذجًا أو كتيبًا دون تسليم ورق.",
        "cta_en": "Open the document generator",
        "cta_ar": "افتح مولّد المستندات",
        "read": 7,
        "qr": {
            "text": "https://blue-fig.example/files/price-list-2026.pdf",
            "text_ar": "https://blue-fig.example/files/قائمة-الأسعار-2026.pdf",
            "alt_en": "A QR code that links to a sample PDF price list",
            "alt_ar": "رمز QR يشير إلى ملف PDF تجريبي لقائمة أسعار",
            "cap_en": ("<strong>A link to a file, not the file itself.</strong> The code carries only "
                       "the address of the PDF. That is why the file has to stay online, and why the "
                       "address here is a deliberately unused one: swap in your own and the code "
                       "works."),
            "cap_ar": ("<strong>رابط إلى ملف، لا الملف نفسه.</strong> لا يحمل الرمز إلا عنوان ملف "
                       "PDF. ولهذا يجب أن يبقى الملف متاحًا على الإنترنت، ولهذا أيضًا كان العنوان هنا "
                       "غير مستخدم عمدًا: استبدله بعنوانك فيعمل الرمز."),
        },
        "en": {
            "title": "How to create a QR code for a PDF or a file",
            "desc": ("Point a code at a price list, a form or a brochure, and make sure it still "
                     "opens on a phone with no app, no login and a weak signal."),
            "lede": ("A file code is a link code with a stricter test: a PDF has to survive a phone "
                     "that does not want to open downloads, a slow connection in a shop, and a "
                     "permission setting that quietly says no. Most failures are not the code at "
                     "all, they are hosting choices. This guide gets those right."),
            "body": """
    <h2 id="what-it-holds">What the code holds</h2>
    <p>Just a URL, for example <code>https://yourdomain.com/files/price-list-2026.pdf</code>. The file lives on a server; the code carries its address. Embedding a PDF inside the code itself is possible in theory and a bad idea in practice: the file has to become plain text, the code becomes a dense black block, and anything longer than a page will not fit at all.</p>
    <p>So the real work is choosing where the file lives and making sure that address opens for a stranger.</p>

    <h2 id="hosting">Host the file somewhere that behaves</h2>
    <ul>
      <li><strong>Your own website folder</strong> is the best option: a clean address like <code>/files/price-list.pdf</code>, no login, no interstitial page, and you control how long it stays there.</li>
      <li><strong>Google Drive</strong> works if the file is shared as "anyone with the link". The share link opens a preview page with a download button, which is one extra tap but perfectly usable.</li>
      <li><strong>Dropbox and similar services</strong> work, but check the link does not open a marketing page asking the visitor to install the app first.</li>
      <li><strong>Anything with an expiring link</strong> is a trap: the code outlives the link, and six months later every printed copy is dead.</li>
    </ul>
    <p>Test the address in a private browser window, logged out, on a phone. If the file downloads silently to a folder instead of showing, many people will assume nothing happened.</p>

    <h2 id="make-it">Make the code</h2>
    <ol>
      <li>Upload the final file to the address you chose. Rename it before uploading if needed: spaces and capitals in a file name become an ugly, error-prone URL.</li>
      <li>Open that URL on a phone and confirm the document appears.</li>
      <li>Copy the URL and paste it into the <a href="/#gen-document">document generator</a>.</li>
      <li>Download the SVG for print and a PNG for email or a website.</li>
      <li>Scan the printed proof. Then scan it once more while the phone is on mobile data rather than office wifi.</li>
    </ol>

    <h2 id="size">File size and the phone reading it</h2>
    <p>Keep the PDF under about 5 MB if you can. A 30 MB brochure that looks fine on a laptop can take a minute on a weak mobile signal, and a minute is long enough for a customer to give up.</p>
    <ul>
      <li><strong>Export for screen</strong> rather than print resolution when the file is meant to be read on a phone: 150 dpi images, not 600.</li>
      <li><strong>Use real text,</strong> not scanned pages. Text PDFs are smaller, sharper at any zoom, and searchable.</li>
      <li><strong>One document per code.</strong> A link to a folder of files forces a choice at the worst moment.</li>
      <li><strong>Name the file in the caption,</strong> e.g. "Price list 2026 (PDF, 1.2 MB)", so the guest knows what will happen.</li>
    </ul>

    <h2 id="place">Where a file code earns its place</h2>
    <p>A trade counter handing out price lists, a clinic reception with registration forms, a showroom brochure, a restaurant wine list, a job advert with a role description, a rental listing with the floor plan. All of them replace a stack of paper with one printed sign.</p>
    <p>Say what the scan gives, not "scan me". "Scan for the full price list" tells a customer whether it is worth the tap. And keep a small stack of printed copies for anyone who prefers paper &mdash; the point is to reduce printing, not to refuse it.</p>

    <h2 id="page">When a page beats a PDF</h2>
    <p>If the content changes, or if it is meant to be read on a phone rather than filed, build a normal web page instead. A page loads faster, reflows to the screen, can carry your phone number and a buy button, and you can edit it without reprinting anything.</p>
    <p>A PDF is the right format when the layout itself matters: a signed contract, a certificate, a design-heavy brochure, a form someone must print and fill in. Otherwise a page is kinder to the reader.</p>

    <h2 id="mistakes">Mistakes worth avoiding</h2>
    <ul>
      <li><strong>Copying the URL from the editor.</strong> A document editor's address often requires your login. Use the published or shared link instead.</li>
      <li><strong>Sharing a Google Doc as "restricted".</strong> The owner sees it, the customer sees a request-access screen.</li>
      <li><strong>Linking to last year's file.</strong> Check the file name and date before printing a thousand flyers.</li>
      <li><strong>Assuming the code is wrong.</strong> Nine times out of ten the code is fine and the file's permissions are not.</li>
      <li><strong>Forgetting the file will move.</strong> If you reorganise the site, the old path breaks. Keep redirects, or leave the file where it is.</li>
    </ul>
""",
            "faq": [
                ("Can the code contain the PDF itself?",
                 "Technically yes for very small files, but the code becomes a dense block that is hard to scan and impossible to print small. A link to the file is better in every practical case."),
                ("Why does the file open on my laptop but not on a customer's phone?",
                 "Almost always permissions or a desktop-only viewer. Test the exact URL in a private window on a phone, logged out, before printing."),
                ("Will the code stop working if I move the file?",
                 "Yes. Point the code at an address you can keep alive &mdash; a stable path on your own domain, or a redirect you control."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR لملف PDF أو أي ملف",
            "desc": "وجّه رمزًا إلى قائمة أسعار أو نموذج أو كتيب، وتأكد من أنه يُفتح على هاتف بلا تطبيق وبلا حساب ومع إشارة ضعيفة، قبل أن تطبعه وتوزعه.",
            "lede": ("رمز الملف هو رمز رابط بشرط أقسى: يجب أن يصمد ملف PDF أمام هاتف لا يحب فتح "
                     "التنزيلات، واتصال بطيء في متجر، وإعداد مشاركة يقول «لا» بهدوء. ومعظم حالات "
                     "الفشل ليست في الرمز بل في اختيار مكان الاستضافة. هذا الدليل يضبط ذلك."),
            "body": """
    <h2 id="what-it-holds">ما الذي يحمله الرمز</h2>
    <p>مجرد رابط، مثل <code>https://yourdomain.com/files/price-list-2026.pdf</code>. فالملف يعيش على خادم، والرمز يحمل عنوانه. أما تضمين ملف PDF داخل الرمز نفسه فممكن نظريًا وسيئ عمليًا: يجب أن يتحول الملف إلى نص عادي، ويصبح الرمز كتلة سوداء كثيفة، وما زاد على صفحة لن يتسع أبدًا.</p>
    <p>فالعمل الحقيقي إذن هو اختيار مكان الملف والتأكد من أن العنوان يُفتح لغريب.</p>

    <h2 id="hosting">استضف الملف في مكان سليم</h2>
    <ul>
      <li><strong>مجلد موقعك</strong> أفضل خيار: عنوان نظيف مثل <code>/files/price-list.pdf</code>، بلا تسجيل دخول ولا صفحة وسيطة، وأنت تتحكم في مدة بقائه.</li>
      <li><strong>‏Google Drive</strong> يعمل إن كان الملف مشتركًا بخيار «أي شخص لديه الرابط». يفتح رابط المشاركة صفحة معاينة فيها زر تنزيل، وهذه لمسة إضافية لكنها مستخدمة تمامًا.</li>
      <li><strong>‏Dropbox وما شابه</strong> يعمل، لكن تحقق من أن الرابط لا يفتح صفحة تسويقية تطلب تثبيت التطبيق أولًا.</li>
      <li><strong>أي رابط ينتهي بعد مدة</strong> فخ: يعيش الرمز أطول من الرابط، وبعد ستة أشهر تموت كل نسخة مطبوعة.</li>
    </ul>
    <p>اختبر العنوان في نافذة تصفح خاصة، دون تسجيل دخول، على هاتف. فإن نُزّل الملف بصمت إلى مجلد بدل عرضه، فكثير من الناس سيفترضون أن شيئًا لم يحدث.</p>

    <h2 id="make-it">أنشئ الرمز</h2>
    <ol>
      <li>ارفع الملف النهائي إلى العنوان الذي اخترته. وأعد تسميته قبل الرفع إن لزم: فالمسافات والحروف الكبيرة في اسم الملف تصنع رابطًا قبيحًا وسهل الخطأ.</li>
      <li>افتح ذلك الرابط على هاتف وتأكد من ظهور المستند.</li>
      <li>انسخ الرابط والصقه في <a href="/?lang=ar#gen-document">مولّد المستندات</a>.</li>
      <li>نزّل SVG للطباعة وPNG للبريد أو الموقع.</li>
      <li>امسح النسخة المطبوعة. ثم امسحها مرة أخرى والهاتف على بيانات الشبكة لا على واي فاي المكتب.</li>
    </ol>

    <h2 id="size">حجم الملف والهاتف الذي يقرأه</h2>
    <p>أبقِ ملف PDF تحت 5 ميغابايت إن أمكن. فالكتيب بحجم 30 ميغابايت الذي يبدو ممتازًا على حاسوب قد يستغرق دقيقة على إشارة هاتف ضعيفة، ودقيقة كافية ليتخلى العميل.</p>
    <ul>
      <li><strong>صدّر للشاشة</strong> لا بدقة الطباعة حين يكون الملف للقراءة على هاتف: صور بدقة 150 نقطة لا 600.</li>
      <li><strong>استخدم نصًا حقيقيًا</strong> لا صفحات ممسوحة. فملف النص أصغر وأحدّ عند أي تكبير وقابل للبحث.</li>
      <li><strong>مستند واحد لكل رمز.</strong> فرابط إلى مجلد ملفات يفرض اختيارًا في أسوأ لحظة.</li>
      <li><strong>اذكر اسم الملف في التعليق</strong>، مثل «قائمة الأسعار 2026 (PDF، 1.2 ميغابايت)»، ليعرف الضيف ما سيحدث.</li>
    </ul>

    <h2 id="place">أين يستحق رمز الملف مكانه</h2>
    <p>منضدة تجارية توزع قوائم أسعار، أو استقبال عيادة فيه نماذج تسجيل، أو كتيب معرض، أو قائمة نبيذ مطعم، أو إعلان وظيفة مع وصف الدور، أو عرض عقار مع مخطط الطابق. وكلها تستبدل رزمة ورق بلافتة مطبوعة واحدة.</p>
    <p>واكتب ما يمنحه المسح، لا «امسحني». فـ«امسح لقائمة الأسعار الكاملة» يخبر العميل هل يستحق الأمر نقرة. وأبقِ رزمة صغيرة من النسخ الورقية لمن يفضّل الورق &mdash; فالهدف تقليل الطباعة لا رفضها.</p>

    <h2 id="page">متى تتفوق الصفحة على PDF</h2>
    <p>إن كان المحتوى يتغير، أو كان مقروءًا على الهاتف لا محفوظًا في ملف، فابنِ صفحة ويب عادية. فالصفحة تُحمَّل أسرع وتتأقلم مع الشاشة، ويمكنها حمل رقم هاتفك وزر شراء، وتستطيع تعديلها دون إعادة طباعة أي شيء.</p>
    <p>وPDF الصيغة الصحيحة حين يكون التصميم نفسه مهمًا: عقد موقّع، أو شهادة، أو كتيب يعتمد على التصميم، أو نموذج يجب طباعته وتعبئته. أما غير ذلك فالصفحة أرحم بالقارئ.</p>

    <h2 id="mistakes">أخطاء تجنّبها</h2>
    <ul>
      <li><strong>نسخ الرابط من المحرّر.</strong> فعنوان محرّر المستندات يحتاج تسجيل دخولك غالبًا. استخدم رابط النشر أو المشاركة.</li>
      <li><strong>مشاركة مستند Google بخيار «مقيّد».</strong> المالك يراه، والعميل يرى شاشة طلب وصول.</li>
      <li><strong>الربط بملف العام الماضي.</strong> تحقق من اسم الملف وتاريخه قبل طباعة ألف منشور.</li>
      <li><strong>افتراض أن الرمز خطأ.</strong> في تسع حالات من عشر يكون الرمز سليمًا وأذونات الملف ليست كذلك.</li>
      <li><strong>نسيان أن الملف سينتقل.</strong> فإن أعدت تنظيم موقعك انكسر المسار القديم. أبقِ إعادات التوجيه أو اترك الملف في مكانه.</li>
    </ul>
    <h2 id="arabic-name-ar">أسماء الملفات العربية</h2>
    <p>إذا كان اسم الملف عربيًا فسيظهر في الرابط على هيئة رموز مئوية طويلة (مثل <code>%D9%82...</code>)، وهذا يعمل لكنه يطيل الرابط ويجعل مراجعته بالعين مستحيلة. الأفضل اسم لاتيني قصير للملف، وعنوان عربي داخل المستند نفسه.</p>
""",
            "faq": [
                ("هل يستطيع الرمز أن يحتوي ملف PDF نفسه؟",
                 "تقنيًا نعم للملفات الصغيرة جدًا، لكن الرمز يصبح كتلة كثيفة صعبة المسح ومستحيلة الطباعة الصغيرة. والرابط إلى الملف أفضل في كل حالة عملية."),
                ("لماذا يُفتح الملف على حاسوبي لا على هاتف العميل؟",
                 "غالبًا بسبب الأذونات أو عارض للحاسوب فقط. اختبر العنوان نفسه في نافذة خاصة على هاتف، دون تسجيل دخول، قبل الطباعة."),
                ("هل يتوقف الرمز إن نقلت الملف؟",
                 "نعم. فوجّه الرمز إلى عنوان تستطيع إبقاءه حيًا &mdash; مسار ثابت على نطاقك، أو إعادة توجيه تملكها."),
            ],
        },
    },
]
