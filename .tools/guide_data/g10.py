# Guide 10 - how to scan a QR code on iPhone and Android.
GUIDES = [
    {
        "slug": "scan-qr-code-iphone-android",
        "gen": None,
        "cat_en": "Scanning",
        "cat_ar": "المسح",
        "card_en": "The built-in way on both systems, and what to do when it will not read.",
        "card_ar": "الطريقة المدمجة في النظامين، وما تفعله حين يرفض القراءة.",
        "cta_en": "Open the QR reader",
        "cta_ar": "افتح قارئ رموز QR",
        "read": 6,
        "qr": {
            "text": "https://easyqr-73ydnd.freebuff.site/",
            "text_ar": "https://easyqr-73ydnd.freebuff.site/?lang=ar",
            "alt_en": "A QR code to practise scanning with",
            "alt_ar": "رمز QR للتدرب على مسحه",
            "cap_en": ("<strong>Practise on this one.</strong> Open the camera on a second phone and "
                       "point it here: it should offer to open this site. Scanning a code on a "
                       "screen is how most people first test their camera, and it works as long as "
                       "the screen is bright."),
            "cap_ar": ("<strong>تدرّب على هذا الرمز.</strong> افتح الكاميرا على هاتف ثانٍ ووجّهها "
                       "هنا: يجب أن تعرض فتح هذا الموقع. ومسح رمز على شاشة هو أول ما يجرّبه معظم "
                       "الناس بكاميرتهم، وهو يعمل ما دامت الشاشة ساطعة."),
        },
        "en": {
            "title": "How to scan a QR code on iPhone (and Android) in seconds",
            "desc": "Scan with the camera you already have, from a screen, a photo or a printout, and check where the code points before you open it or share it.",
            "lede": ("You do not need an app to scan a QR code. Both iPhone and Android read them "
                     "with the camera, and every phone sold in the last several years can do it out "
                     "of the box. This guide covers the built-in method on each system, the awkward "
                     "cases &mdash; a code on your own screen, a photo a friend sent &mdash; and how "
                     "to check a code before trusting it."),
            "body": """
    <h2 id="iphone">On an iPhone</h2>
    <ol>
      <li>Open the built-in <strong>Camera</strong> app. Do not use a third-party app unless you want to.</li>
      <li>Point the phone so the whole code is inside the frame, about 15&ndash;25 cm away.</li>
      <li>Hold still for a second. A yellow button or a banner appears with the content or a link.</li>
      <li>Tap the banner to open it. Nothing opens by itself, which is a safety feature: you get to see the address first.</li>
    </ol>
    <p>If nothing happens, the code may not be a QR code at all &mdash; some are barcodes or the newer dot patterns, which the Camera app also reads, but only from closer. There is also a scanner in Control Center: Settings, Control Center, add <em>Code Scanner</em>.</p>

    <h2 id="android">On an Android phone</h2>
    <ol>
      <li>Open the <strong>Camera</strong> app and point it at the code, as above.</li>
      <li>Or swipe down from the top of the screen, tap the scan icon in quick settings, and point the camera.</li>
      <li>Google Lens works too: it is in the camera app on most phones, and in the Google app.</li>
      <li>Tap the result to open it.</li>
    </ol>
    <p>Menus differ between Samsung, Pixel, Xiaomi and others, but the camera and the quick settings panel cover almost every recent phone. On an older Android version, install a scanner from your app store and check its permissions before using it.</p>

    <h2 id="screen">Scanning a code that is on a screen</h2>
    <p>This is the case that trips people up: a code in an email, on a laptop, or on a website. You cannot scan the screen with the same phone.</p>
    <ul>
      <li><strong>Turn the screen brightness up.</strong> Dimmed laptop screens reflect the room and lower the contrast the camera needs.</li>
      <li><strong>Use a second phone,</strong> or scan from a printout.</li>
      <li><strong>On the same phone, screenshot it</strong> and open the picture, then long-press the code in the photo. iPhone and recent Android both offer to read codes from images.</li>
    </ul>
    <p>If a colleague sends you a code as a photo, that long-press trick is the fastest way to use it without printing anything.</p>

    <h2 id="trouble">When the camera will not read it</h2>
    <ul>
      <li><strong>Get closer, then further.</strong> Both extremes fail: too far and the squares blur, too close and the camera cannot focus.</li>
      <li><strong>Wipe the lens.</strong> A thumbprint on the camera is a surprisingly common cause.</li>
      <li><strong>Change the angle.</strong> A code printed behind glass reflects a window or a lamp; tilt the phone until the reflection moves off the code.</li>
      <li><strong>Look for the white border.</strong> A code cropped tight against dark artwork has no quiet zone to find its edges.</li>
      <li><strong>Try the upload route.</strong> Take a photo of the code and open it in the <a href="/#reader">reader</a> on this site; it decodes the picture in your browser.</li>
    </ul>

    <h2 id="safety">Check before you open</h2>
    <p>A QR code can point anywhere, and a sticker over a real code is a known trick. Three habits cover most of the risk:</p>
    <ol>
      <li><strong>Read the address</strong> shown under the banner. If it is a short link you do not recognise and the context is a payment or a login, stop.</li>
      <li><strong>Never enter a password or a card number</strong> on a page you reached from a printed code, unless you typed the site's address yourself.</li>
      <li><strong>Prefer the official app</strong> for parking, tickets and deliveries, and check the amount and recipient before confirming.</li>
    </ol>
    <p>On iPhone, the banner shows the domain before the page loads. On Android, the preview usually shows the full URL. Use it.</p>

    <h2 id="accessibility">If you cannot see the code well</h2>
    <p>Most phones will read a code held at arm's length while a friend points to it, and the upload route above works with a photo taken by someone else. If you run a venue, print the address in text too: a code is not accessible to everyone, and a readable alternative costs one line on the sign.</p>
""",
            "faq": [
                ("How to scan a QR code on iPhone?",
                 "Open the Camera app, point it at the code and wait for the yellow link or notification, then tap it. Do not take a photo first: the camera reads the code live, with no app and no signup."),
                ("Do I need an app to scan a QR code?",
                 "No. The iPhone Camera app and the Android camera or quick settings scanner read them natively. Apps are only useful for extra features such as saving history."),
                ("Why does my phone open a code but my friend's does not?",
                 "Camera focus, software version and lens condition vary. If one phone refuses, the print is usually too small or too glossy rather than the code being wrong."),
                ("Can I scan a QR code from a photo?",
                 "Yes. Open the photo in the gallery and long-press the code on iPhone or recent Android, or upload the picture to the reader on this site."),
            ],
        },
        "ar": {
            "title": "كيف تمسح رمز QR على آيفون وأندرويد",
            "desc": "امسح بالكاميرا التي بيدك، من شاشة أو صورة أو ورقة مطبوعة، وتحقّق من وجهة الرمز قبل فتحه، مع حلول للكاميرا التي لا تتعرف على الرمز.",
            "lede": ("لا تحتاج تطبيقًا لمسح رمز QR. فآيفون وأندرويد يقرآنه بالكاميرا، وكل هاتف بيع في "
                     "السنوات الأخيرة يستطيع ذلك دون إعداد. يشرح هذا الدليل الطريقة المدمجة في كل "
                     "نظام، والحالات المحرجة &mdash; رمز على شاشتك أنت، أو صورة أرسلها صديق &mdash; "
                     "وكيف تتحقق من رمز قبل الثقة به."),
            "body": """
    <h2 id="iphone">على آيفون</h2>
    <ol>
      <li>افتح تطبيق <strong>الكاميرا</strong> المدمج. ولا تستخدم تطبيقًا خارجيًا إلا إن أردت.</li>
      <li>وجّه الهاتف بحيث يكون الرمز كله داخل الإطار، على مسافة 15&ndash;25 سم تقريبًا.</li>
      <li>ثبّت الهاتف لحظة. يظهر زر أصفر أو شريط يعرض المحتوى أو الرابط.</li>
      <li>اضغط الشريط لفتحه. لا يُفتح شيء تلقائيًا، وهذه ميزة أمان: ترى العنوان أولًا.</li>
    </ol>
    <p>وإن لم يحدث شيء فقد لا يكون ما أمامك رمز QR أصلًا &mdash; فبعضها باركود أو أنماط نقطية أحدث، ويقرأها تطبيق الكاميرا أيضًا لكن من مسافة أقرب. ويوجد ماسح في مركز التحكم: الإعدادات، ثم مركز التحكم، ثم أضف <em>ماسح الرموز</em>.</p>

    <h2 id="android">على هاتف أندرويد</h2>
    <ol>
      <li>افتح تطبيق <strong>الكاميرا</strong> ووجّهه إلى الرمز كما سبق.</li>
      <li>أو اسحب من أعلى الشاشة، واضغط أيقونة المسح في الإعدادات السريعة، ووجّه الكاميرا.</li>
      <li>ويعمل Google Lens أيضًا: فهو داخل تطبيق الكاميرا في معظم الهواتف وداخل تطبيق Google.</li>
      <li>اضغط النتيجة لفتحها.</li>
    </ol>
    <p>تختلف القوائم بين سامسونج وPixel وشاومي وغيرها، لكن الكاميرا ولوحة الإعدادات السريعة تغطيان كل هاتف حديث تقريبًا. وعلى إصدار أندرويد قديم ثبّت ماسحًا من متجر التطبيقات وتحقق من أذونه قبل استخدامه.</p>

    <h2 id="screen">مسح رمز على شاشة</h2>
    <p>هذه هي الحالة التي تحيّر الناس: رمز في بريد إلكتروني أو على حاسوب أو في موقع. ولا يمكنك مسح الشاشة بالهاتف نفسه.</p>
    <ul>
      <li><strong>ارفع سطوع الشاشة.</strong> فشاشات الحاسوب الخافتة تعكس الغرفة وتقلل التباين الذي تحتاجه الكاميرا.</li>
      <li><strong>استخدم هاتفًا ثانيًا،</strong> أو امسح من نسخة مطبوعة.</li>
      <li><strong>أو خذ لقطة شاشة على الهاتف نفسه</strong> وافتح الصورة، ثم اضغط مطولًا على الرمز فيها. يعرض آيفون وأندرويد الحديث قراءة الرموز من الصور.</li>
    </ul>
    <p>وإن أرسل لك زميل رمزًا كصورة، فحيلة الضغط المطول أسرع طريق لاستخدامه دون طباعة.</p>

    <h2 id="trouble">عندما ترفض الكاميرا القراءة</h2>
    <ul>
      <li><strong>اقترب ثم ابتعد.</strong> فالطرفان يفشلان: البعد يضبّب المربعات، والقرب يمنع التركيز.</li>
      <li><strong>امسح العدسة.</strong> فبصمة الإصبع على الكاميرا سبب شائع بشكل مفاجئ.</li>
      <li><strong>غيّر الزاوية.</strong> فالرمز المطبوع خلف زجاج يعكس نافذة أو مصباحًا؛ أمل الهاتف حتى يزول الانعكاس عن الرمز.</li>
      <li><strong>ابحث عن الحد الأبيض.</strong> فالرمز المقصوص ملاصقًا لتصميم داكن لا يجد هامشًا هادئًا ليتعرف على حدوده.</li>
      <li><strong>جرّب طريق الرفع.</strong> صوّر الرمز وافتح الصورة في <a href="/?lang=ar#reader">القارئ</a> في هذا الموقع؛ يفكّ الصورة داخل متصفحك.</li>
    </ul>

    <h2 id="safety">تحقّق قبل الفتح</h2>
    <p>قد يشير رمز QR إلى أي مكان، وتغطية الرمز الحقيقي بملصق حيلة معروفة. وثلاث عادات تغطي معظم الخطر:</p>
    <ol>
      <li><strong>اقرأ العنوان</strong> الظاهر تحت الشريط. فإن كان رابطًا مختصرًا لا تعرفه والسياق دفع أو تسجيل دخول، فتوقف.</li>
      <li><strong>لا تُدخل كلمة مرور ولا رقم بطاقة</strong> في صفحة وصلت إليها من رمز مطبوع، إلا إن كتبت عنوان الموقع بنفسك.</li>
      <li><strong>فضّل التطبيق الرسمي</strong> للمواقف والتذاكر والتوصيل، وتحقق من المبلغ والمستلم قبل التأكيد.</li>
    </ol>
    <p>على آيفون يعرض الشريط النطاق قبل تحميل الصفحة، وعلى أندرويد يعرض المعاينة الرابط الكامل عادةً. استخدم ذلك.</p>

    <h2 id="accessibility">إن لم تستطع رؤية الرمز جيدًا</h2>
    <p>تقرأ معظم الهواتف رمزًا مرفوعًا على طول الذراع بينما يشير إليه صديق، وطريق الرفع أعلاه يعمل بصورة يلتقطها شخص آخر. وإن كنت تدير مكانًا فاطبع العنوان نصًا أيضًا: فالرمز ليس متاحًا للجميع، والبديل المقروء يكلّف سطرًا على اللافتة.</p>
    <h2 id="far-ar">مسح لافتة من بعيد</h2>
    <p>على لافتة في الشارع أو ملصق على واجهة محل لا تحاول ملء الشاشة بالرمز. قرّب الهاتف حتى يصبح الرمز نحو ثلث عرض الشاشة، ثم ثبّت يدك ثانيتين. فالتركيز التلقائي يحتاج وقتًا أطول في الضوء الساطع، والاهتزاز يفسد كل شيء.</p>
    <p>وإن كانت اللافتة عالية أو خلف زجاج، فجرّب زاوية جانبية بدل مواجهتها مباشرة؛ فالانعكاس يزول عند الميل، والكاميرا تقرأ الرمز المائل ما دام كاملًا داخل الإطار.</p>

    <h2 id="no-camera-ar">إن لم تعمل الكاميرا</h2>
    <p>بعض الهواتف القديمة لا تقرأ الرموز في تطبيق الكاميرا. اطلب من صديق أن يصوّر الرمز ويرسله لك، ثم افتح الصورة واضغط الرمز مطولًا، أو ارفع الصورة إلى قارئ QR في متصفحك. وتبقى الطريقة الأضمن أن تكتب العنوان الظاهر تحت الرمز يدويًا.</p>
    <p>وإن كنت في مكان مزدحم، فابحث عن مصدر ضوء لا عن مسافة أقرب: الضوء من الجانب يبرز حواف المربعات، والضوء من خلف الرمز يجعل الكاميرا تقيس الإضاءة على الهالة البيضاء تحديدًا.</p>
""",
            "faq": [
                ("هل أحتاج تطبيقًا لمسح رمز QR؟",
                 "لا. فتطبيق كاميرا آيفون وماسح كاميرا أندرويد أو الإعدادات السريعة يقرآنه أصليًا. والتطبيقات مفيدة لميزات إضافية مثل حفظ السجل فقط."),
                ("لماذا يفتح هاتفي الرمز ولا يفتحه هاتف صديقي؟",
                 "يختلف تركيز الكاميرا وإصدار النظام وحالة العدسة. وإن رفض هاتف واحد فالطباعة غالبًا صغيرة أو لامعة لا أن الرمز خطأ."),
                ("هل أستطيع مسح رمز من صورة؟",
                 "نعم. افتح الصورة في المعرض واضغط الرمز مطولًا على آيفون أو أندرويد الحديث، أو ارفع الصورة إلى القارئ في هذا الموقع."),
            ],
        },
    },
]
