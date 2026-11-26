# Guide 13 - are QR codes safe?
GUIDES = [
    {
        "slug": "are-qr-codes-safe",
        "gen": None,
        "cat_en": "Safety",
        "cat_ar": "الأمان",
        "card_en": "What a code can and cannot do, and the sticker scam to look for.",
        "card_ar": "ما يستطيع الرمز فعله وما لا يستطيع، واحتيال الملصق الذي تبحث عنه.",
        "cta_en": "Open the QR reader",
        "cta_ar": "افتح قارئ رموز QR",
        "read": 7,
        "qr": {
            "text": "https://easyqr-73ydnd.freebuff.site/privacy",
            "text_ar": "https://easyqr-73ydnd.freebuff.site/privacy",
            "alt_en": "A QR code pointing to this site's privacy page, for checking where a code leads",
            "alt_ar": "رمز QR يشير إلى صفحة الخصوصية في هذا الموقع، للتحقق من وجهة الرمز",
            "cap_en": ("<strong>Practise checking a destination.</strong> Scan this with your camera, "
                       "but do not tap yet: read the address first. It should say "
                       "<code>easyqr-73ydnd.freebuff.site/privacy</code>, and only then is it safe "
                       "to open. That two-second habit defeats most QR attacks."),
            "cap_ar": ("<strong>تدرّب على فحص الوجهة.</strong> امسح هذا بكاميرتك، لكن لا تضغط بعد: "
                       "اقرأ العنوان أولًا. يجب أن يظهر "
                       "<code>easyqr-73ydnd.freebuff.site/privacy</code>، وعندها فقط يصبح فتحه آمنًا. "
                       "هذه العادة التي تستغرق ثانيتين تُفشل معظم هجمات QR."),
        },
        "en": {
            "title": "Are QR codes safe? How to spot a fake or malicious QR code",
            "desc": ("A QR code is just text. What makes one dangerous is where it sends you, plus "
                     "the sticker scam at tills and the five-second check that stops it."),
            "lede": ("A QR code cannot install a virus by itself, and it cannot read your phone. It "
                     "can only give you a piece of text, usually a web address, that your phone "
                     "offers to open. That makes most codes safe and a few genuinely dangerous, and "
                     "the difference is visible before you tap."),
            "body": """
    <h2 id="what-it-can-do">What a code can and cannot do</h2>
    <p>A QR code is a container. It holds text: a link, a WiFi password, a phone number, a calendar entry. Your phone decodes the text and offers an action, and you decide whether to take it.</p>
    <p>It cannot:</p>
    <ul>
      <li><strong>Install an app silently.</strong> A code may offer a download, but you still confirm it.</li>
      <li><strong>Read your contacts or photos.</strong> That needs a permission prompt inside a real app, not a pattern of squares.</li>
      <li><strong>Access your banking app.</strong> It can open a web page that imitates one, which is the actual risk.</li>
    </ul>
    <p>So the danger is never the pattern; it is the destination, and the hurry of the person holding the phone.</p>

    <h2 id="attacks">The four attacks worth knowing</h2>
    <ul>
      <li><strong>The sticker swap.</strong> Someone sticks their own code over the real one at a parking meter, a restaurant table or a parcel locker, so your payment goes to them. The code looks legitimate because it is stuck where the real one was.</li>
      <li><strong>The fake login page.</strong> A code opens a page that looks exactly like your bank, cloud storage or a delivery company, then asks you to sign in "to confirm". This is why a code in an unexpected letter or email deserves suspicion.</li>
      <li><strong>The short link.</strong> A shortened address hides where it goes, which is fine for a known brand and a red flag for a payment request.</li>
      <li><strong>The too-good offer.</strong> A flyer with a code promising a large discount or a prize, printed on a plain sheet of paper, outside a real shop.</li>
    </ul>

    <h2 id="check">The five-second check</h2>
    <ol>
      <li><strong>Do not tap immediately.</strong> Both iPhone and Android show a preview with the address before anything opens.</li>
      <li><strong>Read the domain</strong> right-to-left from the dot: <code>bank.com.evil.example</code> is not your bank, however it starts.</li>
      <li><strong>Be suspicious of a login prompt.</strong> No legitimate service needs you to scan a code to sign in.</li>
      <li><strong>Look at the physical code.</strong> Is it a sticker on top of an older sticker? Is it crooked, or a different material from the sign around it?</li>
      <li><strong>Close anything that asks for a card number</strong> when you expected to be paying a known business.</li>
    </ol>

    <h2 id="scanned">If you already scanned something bad</h2>
    <ul>
      <li><strong>If nothing opened and you did not enter anything,</strong> you are almost certainly fine. A code by itself does nothing.</li>
      <li><strong>If you entered a password,</strong> change it on that service immediately, from a device you trust, and turn on two-factor authentication.</li>
      <li><strong>If you entered card details,</strong> call your bank, freeze the card and dispute any charge you do not recognise.</li>
      <li><strong>If you installed something,</strong> delete the app and run the phone's own security check; avoid "cleaner" apps that promise to fix it.</li>
      <li><strong>Report the physical code</strong> to the business or the venue, because the next person will scan the same sticker.</li>
    </ul>

    <h2 id="venue">If you print codes yourself</h2>
    <ul>
      <li><strong>Print the code into the design</strong> rather than as a loose sticker, and laminate it where possible.</li>
      <li><strong>Keep it where staff can see it.</strong> A code facing away from the counter is the easiest one to cover.</li>
      <li><strong>Add the destination in text:</strong> "pay at bluefig.example" defeats a swapped sticker in one line.</li>
      <li><strong>Inspect it daily.</strong> Ten seconds at opening, especially on anything involving money.</li>
      <li><strong>Never print a code that asks customers for a password.</strong> It trains them to do the dangerous thing.</li>
    </ul>

    <h2 id="inspect">Check a code without scanning it</h2>
    <p>A scanner app or the reader on this site will decode a code and show the text, so you can inspect a suspicious flyer without opening anything. Photograph the code, upload the photo to the <a href="/#reader">reader</a>, and read the result before deciding. On a phone, long-pressing a code in a photo also offers to read it, and you can usually see the address before confirming.</p>
""",
            "faq": [
                ("Are QR codes made in a browser safe to use?",
                 "Codes made here are generated on your own device, with no signup and no watermark, so the content never leaves your browser. Whether a code is safe depends on where it points, not on how it was made."),
                ("Can a QR code give my phone a virus?",
                 "Not by itself. It can open a download page or a malicious site, but something still has to be installed or a password entered. Keep the phone's software updated and you remove most of the remaining risk."),
                ("Are codes from big brands safe?",
                 "Usually, but check the address anyway. Attackers print convincing fake flyers with real-looking branding, and a sticker on a genuine poster looks genuine too."),
                ("What should I do about a suspicious code in a public place?",
                 "Do not scan it. Tell the business or the venue, since a sticker over their code is their problem to remove, and photograph it if you want to report it."),
            ],
        },
        "ar": {
            "title": "هل رموز QR آمنة؟ كيف تكتشف رمزًا مزيّفًا",
            "desc": "رمز QR مجرد نص، والخطر في الوجهة التي يرسلك إليها. كيف تكتشف الملصق المزيّف على المناضد، وفحص الثواني الخمس الذي يوقف الاحتيال قبل المسح.",
            "lede": ("لا يستطيع رمز QR أن يثبّت فيروسًا بنفسه، ولا أن يقرأ هاتفك. كل ما يستطيعه أن "
                     "يعطيك نصًا، غالبًا عنوان موقع، يعرض هاتفك فتحه. وهذا يجعل معظم الرموز آمنة "
                     "وقليلًا منها خطرًا فعلًا، والفرق مرئي قبل أن تضغط."),
            "body": """
    <h2 id="what-it-can-do">ما يستطيع الرمز فعله وما لا يستطيع</h2>
    <p>رمز QR وعاء. يحمل نصًا: رابطًا أو كلمة مرور واي فاي أو رقم هاتف أو مدخل تقويم. ويفكّ هاتفك النص ويعرض إجراءً، وأنت تقرر إن كنت ستتخذه.</p>
    <p>ولا يستطيع:</p>
    <ul>
      <li><strong>تثبيت تطبيق بصمت.</strong> فقد يعرض الرمز تنزيلًا، لكنك تؤكد ذلك بنفسك.</li>
      <li><strong>قراءة جهات اتصالك أو صورك.</strong> فذلك يحتاج طلب إذن داخل تطبيق حقيقي، لا نمط مربعات.</li>
      <li><strong>الوصول إلى تطبيق بنكك.</strong> يستطيع فتح صفحة ويب تقلّده، وهذا هو الخطر الفعلي.</li>
    </ul>
    <p>فالخطر ليس في النمط أبدًا؛ إنه في الوجهة، وفي عجلة من يحمل الهاتف.</p>

    <h2 id="attacks">أربعة هجمات تستحق المعرفة</h2>
    <ul>
      <li><strong>تبديل الملصق.</strong> يلصق أحدهم رمزه فوق الرمز الحقيقي في عداد مواقف أو طاولة مطعم أو خزانة طرود، فيذهب دفعك إليه. ويبدو الرمز شرعيًا لأنه ملصق حيث كان الحقيقي.</li>
      <li><strong>صفحة الدخول المزيّفة.</strong> يفتح الرمز صفحة تشبه بنكك أو تخزينك السحابي أو شركة توصيل تمامًا، ثم تطلب تسجيل الدخول «للتأكيد». ولهذا يستحق الرمز في رسالة غير متوقعة الشك.</li>
      <li><strong>الرابط المختصر.</strong> يخفي العنوان وجهته، وهذا مقبول من علامة معروفة ومؤشر خطر في طلب دفع.</li>
      <li><strong>العرض الأجمل من الواقع.</strong> منشور برمز يَعِد بخصم كبير أو جائزة، مطبوع على ورقة عادية، خارج متجر حقيقي.</li>
    </ul>

    <h2 id="check">فحص الثواني الخمس</h2>
    <ol>
      <li><strong>لا تضغط فورًا.</strong> يعرض آيفون وأندرويد معاينة بالعنوان قبل فتح أي شيء.</li>
      <li><strong>اقرأ النطاق</strong> من اليمين إلى النقطة: <code>bank.com.evil.example</code> ليس بنكك مهما كانت بدايته.</li>
      <li><strong>اشك في طلب تسجيل دخول.</strong> فلا خدمة شرعية تحتاج أن تمسح رمزًا لتسجيل الدخول.</li>
      <li><strong>انظر إلى الرمز المادي.</strong> هل هو ملصق فوق ملصق أقدم؟ هل هو مائل أو من مادة مختلفة عن اللافتة حوله؟</li>
      <li><strong>أغلق أي شيء يطلب رقم بطاقة</strong> وأنت تتوقع الدفع لنشاط تعرفه.</li>
    </ol>

    <h2 id="scanned">إن مسحت شيئًا سيئًا بالفعل</h2>
    <ul>
      <li><strong>إن لم يُفتح شيء ولم تُدخل شيئًا،</strong> فأنت على الأرجح بخير. فالرمز وحده لا يفعل شيئًا.</li>
      <li><strong>إن أدخلت كلمة مرور،</strong> فغيّرها في تلك الخدمة فورًا من جهاز تثق به، وفعّل التحقق بخطوتين.</li>
      <li><strong>إن أدخلت بيانات بطاقة،</strong> فاتصل ببنكك وجمّد البطاقة واعترض على أي خصم لا تعرفه.</li>
      <li><strong>إن ثبّت شيئًا،</strong> فاحذف التطبيق وشغّل فحص الأمان في الهاتف؛ وتجنّب تطبيقات «التنظيف» التي تعِد بإصلاحه.</li>
      <li><strong>أبلغ المكان عن الرمز المادي،</strong> لأن الشخص التالي سيمسح الملصق نفسه.</li>
    </ul>

    <h2 id="venue">إن كنت تطبع رموزًا بنفسك</h2>
    <ul>
      <li><strong>اطبع الرمز داخل التصميم</strong> لا كملصق سائب، وغلّفه إن أمكن.</li>
      <li><strong>أبقِه حيث يراه الموظفون.</strong> فالرمز الموجّه بعيدًا عن المنضدة أسهل ما يُغطّى.</li>
      <li><strong>اكتب الوجهة نصًا:</strong> «ادفع على bluefig.example» تُفشل الملصق المستبدل بسطر واحد.</li>
      <li><strong>افحصه يوميًا.</strong> عشر ثوانٍ عند الافتتاح، خصوصًا في كل ما يتعلق بالمال.</li>
      <li><strong>لا تطبع رمزًا يطلب من العملاء كلمة مرور.</strong> فهو يدرّبهم على الفعل الخطر.</li>
    </ul>

    <h2 id="inspect">افحص رمزًا دون مسحه</h2>
    <p>يفكّ تطبيق مسح أو القارئ في هذا الموقع الرمز ويعرض النص، فتفحص منشورًا مشبوهًا دون فتح شيء. صوّر الرمز، وارفع الصورة إلى <a href="/?lang=ar#reader">القارئ</a>، واقرأ النتيجة قبل أن تقرر. وعلى الهاتف، الضغط المطول على رمز في صورة يعرض قراءته أيضًا، وترى العنوان عادةً قبل التأكيد.</p>
    <h2 id="email-ar">رموز في البريد والرسائل</h2>
    <p>الرمز في رسالة بريد غير متوقعة يستحق شكًا أكبر من الرمز على جدار متجر. فالمتجر معروف ومكانه معروف، أما المرسل فقد يكون أي أحد. والقاعدة العملية: لا تمسح رمزًا أرسلته جهة تدّعي أنها بنكك أو شركة توصيل. ادخل إلى حسابك بالطريقة المعتادة، أو اتصل بالرقم المطبوع على بطاقتك، لا بالرقم الموجود في الرسالة.</p>
    <p>وكذلك الحال في رسائل واتساب من أرقام مجهولة تحمل رمزًا وعبارة «امسح للتحقق». فلا يوجد تحقق يحتاج رمزًا من مرسل غريب، وأي صفحة تطلب كلمة مرور بعد المسح هي الفخ نفسه.</p>
    <p>وإن كان الرمز على طاولة مطعم أو منضدة مقهى، فانظر إليه قبل المسح: ملصق جديد فوق ملصق قديم، أو ملصق بزوايا مرتفعة، علامة كافية للتوقف. واسأل الموظف عند أي شك في الدفع، فالسؤال يكلّف ثانيتين، والثقة التي تعود إلى الزبون تستحق أكثر من ذلك بكثير.</p>
""",
            "faq": [
                ("هل يمكن أن ينقل رمز QR فيروسًا إلى هاتفي؟",
                 "لا بنفسه. قد يفتح صفحة تنزيل أو موقعًا خبيثًا، لكن يبقى شيء يجب تثبيته أو كلمة مرور تُدخل. وإبقاء نظام الهاتف محدّثًا يزيل معظم الخطر المتبقي."),
                ("هل رموز العلامات الكبيرة آمنة؟",
                 "غالبًا، لكن تحقق من العنوان على أي حال. فالمهاجمون يطبعون منشورات مزيّفة مقنعة بهوية تبدو حقيقية، والملصق على ملصق أصلي يبدو أصليًا أيضًا."),
                ("ماذا أفعل بشأن رمز مشبوه في مكان عام؟",
                 "لا تمسحه. أخبر المتجر أو المكان، لأن الملصق فوق رمزهم مشكلتهم هم لإزالته، وصوّره إن أردت الإبلاغ عنه."),
            ],
        },
    },
]
