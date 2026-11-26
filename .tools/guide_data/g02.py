# Guide 2 - a WiFi code that lets guests join without typing the password.
GUIDES = [
    {
        "slug": "wifi-qr-code-guests",
        "gen": "wifi",
        "cat_en": "For guests",
        "cat_ar": "للضيوف",
        "card_en": "One scan joins the network, plus how to hand out the password safely.",
        "card_ar": "مسحة واحدة تنضم إلى الشبكة، مع طريقة آمنة لمشاركة كلمة المرور.",
        "cta_en": "Open the WiFi generator",
        "cta_ar": "افتح مولّد الواي فاي",
        "read": 8,
        "qr": {
            "text": "WIFI:T:WPA;S:CafeGuest;P:flatwhite24;;",
            "text_ar": "WIFI:T:WPA;S:شبكة_المقهى;P:قهوة2026;;",
            "alt_en": "A WiFi QR code for a demo guest network",
            "alt_ar": "رمز QR لواي فاي لشبكة ضيوف تجريبية",
            "cap_en": ("<strong>A real WiFi code for a made-up network.</strong> It encodes a guest "
                       "network called <code>CafeGuest</code> with the password "
                       "<code>flatwhite24</code>, so scanning it will not connect you to anything "
                       "&mdash; the format is what matters. Your own network name and password go in "
                       "the same two fields."),
            "cap_ar": ("<strong>رمز واي فاي حقيقي لشبكة وهمية.</strong> يرمّز شبكة ضيوف باسم "
                       "<code>شبكة_المقهى</code> وكلمة مرور <code>قهوة2026</code>، فمسحه لن يوصلك "
                       "بأي شيء &mdash; المهم هو الصيغة. واسم شبكتك وكلمة مرورها يوضعان في الحقلين "
                       "نفسيهما."),
        },
        "en": {
            "title": "WiFi QR code for guests: one scan to join",
            "desc": ("Put your guest network on a card and let visitors join with one tap. What the "
                     "code contains, how to handle awkward passwords, and how to keep it safe."),
            "lede": ("A WiFi QR code for guests turns the most tedious part of hospitality &mdash; spelling out a "
                     "password across a noisy room &mdash; into one gesture. The phone reads the "
                     "network name and password from the code, shows a Join button, and connects. "
                     "This guide builds one for a guest network and covers the details that decide "
                     "whether it works on an iPhone in low light."),
            "body": """
    <h2 id="what-is-inside">What is inside a WiFi code</h2>
    <p>The code holds the network name and password as plain text in a format phones already recognise, starting with <code>WIFI:</code>. Nothing is sent to a server; the phone reads the text and talks to your router exactly as if the password had been typed.</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>Field</th><th>Meaning</th><th>What to put there</th></tr></thead>
        <tbody>
          <tr><td><code>T:</code></td><td>Security</td><td><code>WPA</code> for WPA2 and WPA3, <code>WEP</code> only for very old routers, <code>nopass</code> for an open network.</td></tr>
          <tr><td><code>S:</code></td><td>Network name (SSID)</td><td>Exactly as the router broadcasts it, capitals and spaces included.</td></tr>
          <tr><td><code>P:</code></td><td>Password</td><td>Case sensitive. Leave it empty when the network is open.</td></tr>
          <tr><td><code>H:</code></td><td>Hidden network</td><td><code>true</code> only if the router does not broadcast its name.</td></tr>
        </tbody>
      </table>
    </div>
    <p>If the network has a separate password for a captive portal &mdash; the page where guests tick a box &mdash; the code gets them onto the network but they will still see that page. That is normal and worth a line of small print on the card.</p>

    <h2 id="before">Before you make the code</h2>
    <ul>
      <li><strong>Use a guest network.</strong> Most routers offer one that keeps visitors away from your computers, printer and shared files. A code on a table gives away whatever network it points at, so point it at the guest one.</li>
      <li><strong>Get the exact name.</strong> Open the wifi settings on a phone that is already connected and copy the name character by character. A trailing space is a common invisible mistake.</li>
      <li><strong>Decide who may know it.</strong> A printed code is a password on the wall. If that is not acceptable, do not print one.</li>
    </ul>

    <h2 id="make-it">Make the code in four steps</h2>
    <ol>
      <li>Open the <a href="/#gen-wifi">WiFi generator</a> on this site.</li>
      <li>Type the network name, then the password. Choose the security type your router uses &mdash; WPA2 and WPA3 both count as <code>WPA</code>.</li>
      <li>Tick "hidden network" only if the router really hides its name.</li>
      <li>Download the SVG for print, or the PNG for a phone or a screen. Keep a copy of the design file: if you change the password you will print again.</li>
    </ol>
    <p>The generator shows one line of plain text next to the preview &mdash; the exact string inside the code. Read it once. A missing semicolon or a misplaced field is invisible in the picture and obvious in the text.</p>

    <h2 id="tricky">Passwords with awkward characters</h2>
    <p>The format uses semicolons and colons as separators, so those characters inside the name or password must be escaped with a backslash. A password of <code>tea;time</code> is stored as <code>tea\\;time</code>, and a network called <code>Cafe:24</code> becomes <code>Cafe\\:24</code>. Backslash, comma and double quote are escaped the same way.</p>
    <p>The generator does this for you, but there is a better fix: use a password made of plain letters and digits. Guests who cannot join because of an escaped character will not tell you &mdash; they will just use their mobile data.</p>

    <h2 id="safety">Handing out a password safely</h2>
    <ul>
      <li><strong>Guest network, not the office LAN.</strong> The whole point is that a stranger on the code cannot reach your files.</li>
      <li><strong>Do not post the code online.</strong> A photo on social media is a password shared with everyone who finds the photo.</li>
      <li><strong>Plan for a password change.</strong> Keep the source design so a new code means five minutes, not a redesign. Print on a card you can replace, not on a painted wall.</li>
      <li><strong>Switch the guest network off after the event.</strong> The printed code stops working without you having to collect the cards.</li>
      <li><strong>Never encode a network you do not own.</strong> Ask the owner first, even in a rented office.</li>
    </ul>

    <h2 id="print">Printing and placing</h2>
    <p>A WiFi code carries very little text, so the pattern stays open and scans easily. Even so, print it large enough to be read from where a guest stands:</p>
    <ul>
      <li>At least 3 cm across on a table card, 6&ndash;8 cm for a wall sign.</li>
      <li>Black on white, with a clear white margin around the code.</li>
      <li>Matte paper or matte laminate. Gloss reflects ceiling lights into the camera.</li>
      <li>Keep it flat; a card taped around a bottle or a curved stand is much harder to scan.</li>
      <li>Add one line of text: the network name, and the password in small type, so nobody is stuck when a camera refuses.</li>
    </ul>
    <h2 id="trouble">When a guest cannot connect</h2>
    <ul>
      <li><strong>Wrong security type.</strong> WPA2 and WPA3 must go in as <code>WPA</code>. Choosing <code>WEP</code> makes modern phones fail.</li>
      <li><strong>The name does not match.</strong> Compare against the router's own settings page, not against memory.</li>
      <li><strong>Enterprise networks.</strong> Networks that ask for a username as well as a password cannot be carried by this format. Guests must type those credentials.</li>
      <li><strong>The router limits devices.</strong> Some routers cap the number of clients or require the owner to approve each one.</li>
      <li><strong>The card is too small, glossy or crumpled.</strong> Rescan closer, or reprint matte at a larger size.</li>
    </ul>
""",
            "faq": [
                ("How do I make a WiFi QR code for guests?",
                 "Open the free WiFi QR code generator, type the guest network name and password, choose WPA, then print the code at 3 cm or more. It runs in your browser, with no signup and no watermark, so the password is never uploaded."),
                ("Do iPhones and Androids both join from a WiFi code?",
                 "iPhones recognise it in the Camera app from iOS 11 onwards. Android handles it in the camera and in the quick settings scanner from Android 10. Older Android versions may need a free scanner app, which is why the printed password is worth keeping."),
                ("Can a WiFi code be used without asking?",
                 "Yes. Anyone who sees it can join, and the phone remembers the password afterwards. Treat the printed card as a password, and use a guest network that you can switch off."),
                ("Why does the code connect but no page loads?",
                 "That is usually the captive portal: the network lets you on, then asks you to accept terms on a page. Nothing is wrong with the code, but the card should mention the extra step."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR للواي فاي ليدخل الضيوف دون كتابة كلمة المرور",
            "desc": "ضع شبكة الضيوف على بطاقة ليدخل الزائر بلمسة واحدة. ما يحتويه الرمز، وكيف تتعامل مع كلمات المرور الصعبة، وكيف تحافظ على أمانه مع الضيوف.",
            "lede": ("رمز الواي فاي يحوّل أكثر جوانب الضيافة إزهاقًا &mdash; تهجئة كلمة مرور في "
                     "مكان مزدحم &mdash; إلى إيماءة واحدة. يقرأ الهاتف اسم الشبكة وكلمة المرور من "
                     "الرمز، ويعرض زر الانضمام، ثم يتصل. يبني هذا الدليل رمزًا لشبكة ضيوف ويشرح "
                     "التفاصيل التي تحدد نجاحه على آيفون في إضاءة خفيفة."),
            "body": """
    <h2 id="what-is-inside">ما الذي يوجد داخل رمز الواي فاي</h2>
    <p>يحمل الرمز اسم الشبكة وكلمة المرور كنص عادي بصيغة تعرفها الهواتف مسبقًا وتبدأ بـ<code>WIFI:</code>. ولا يُرسل شيء إلى أي خادم؛ يقرأ الهاتف النص ويتواصل مع راوترك تمامًا كما لو كُتبت كلمة المرور يدويًا.</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>الحقل</th><th>المعنى</th><th>ما تكتبه</th></tr></thead>
        <tbody>
          <tr><td><code>T:</code></td><td>نوع الحماية</td><td><code>WPA</code> لـWPA2 وWPA3، و<code>WEP</code> للراوترات القديمة جدًا فقط، و<code>nopass</code> للشبكة المفتوحة.</td></tr>
          <tr><td><code>S:</code></td><td>اسم الشبكة</td><td>كما يبثّه الراوتر بالضبط، مع الحروف الكبيرة والمسافات.</td></tr>
          <tr><td><code>P:</code></td><td>كلمة المرور</td><td>حساسة لحالة الأحرف. اتركها فارغة إن كانت الشبكة مفتوحة.</td></tr>
          <tr><td><code>H:</code></td><td>شبكة مخفية</td><td><code>true</code> فقط إذا كان الراوتر لا يبثّ اسمه.</td></tr>
        </tbody>
      </table>
    </div>
    <p>وإذا كانت الشبكة تستخدم صفحة دخول منفصلة &mdash; الصفحة التي يوافق فيها الضيف على الشروط &mdash; فسيوصله الرمز إلى الشبكة لكنه سيرى تلك الصفحة. هذا طبيعي ويستحق سطرًا صغيرًا على البطاقة.</p>

    <h2 id="before">قبل أن تنشئ الرمز</h2>
    <ul>
      <li><strong>استخدم شبكة ضيوف.</strong> توفر معظم الراوترات شبكة تُبعد الزوار عن حواسيبك وطابعتك وملفاتك المشتركة. والرمز على الطاولة يمنح ما يشير إليه، فوجّهه إلى شبكة الضيوف.</li>
      <li><strong>خذ الاسم بدقة.</strong> افتح إعدادات الواي فاي على هاتف متصل وانسخ الاسم حرفًا بحرف. فالمسافة الزائدة خطأ شائع لا يُرى.</li>
      <li><strong>قرّر من يحق له معرفتها.</strong> الرمز المطبوع كلمة مرور على الحائط. وإن لم يكن ذلك مقبولًا فلا تطبعه.</li>
    </ul>

    <h2 id="make-it">أنشئ الرمز في أربع خطوات</h2>
    <ol>
      <li>افتح <a href="/?lang=ar#gen-wifi">مولّد الواي فاي</a> في هذا الموقع.</li>
      <li>اكتب اسم الشبكة ثم كلمة المرور. واختر نوع الحماية الذي يستخدمه راوترك &mdash; وWPA2 وWPA3 كلتاهما تُكتب <code>WPA</code>.</li>
      <li>اختر «شبكة مخفية» فقط إن كان الراوتر يخفي اسمه فعلًا.</li>
      <li>نزّل SVG للطباعة أو PNG لهاتف أو شاشة. واحتفظ بنسخة من ملف التصميم: فإن غيّرت كلمة المرور ستطبع من جديد.</li>
    </ol>
    <p>يعرض المولّد سطرًا واحدًا من النص العادي بجوار المعاينة &mdash; النص نفسه الموجود داخل الرمز. اقرأه مرة واحدة، فالفاصلة المنقوطة الناقصة أو الحقل في غير موضعه لا يُرى في الصورة ويظهر بوضوح في النص.</p>

    <h2 id="tricky">كلمات المرور ذات الأحرف الصعبة</h2>
    <p>تستخدم الصيغة الفاصلة المنقوطة والنقطتين فاصلين، فما يظهر منهما داخل الاسم أو كلمة المرور يجب تهريبه بشرطة مائلة معكوسة. فكلمة المرور <code>tea;time</code> تُخزَّن <code>tea\\;time</code>، والشبكة <code>Cafe:24</code> تصير <code>Cafe\\:24</code>. وتُهرَّب الشرطة المعكوسة والفاصلة وعلامة الاقتباس بالطريقة نفسها.</p>
    <p>والمولّد يفعل ذلك نيابةً عنك، لكن هناك حل أفضل: استخدم كلمة مرور من حروف وأرقام عادية. فالضيف الذي لا يستطيع الانضمام بسبب حرف مهرَّب لن يخبرك &mdash; سيستخدم بيانات هاتفه فقط.</p>

    <h2 id="safety">مشاركة كلمة المرور بأمان</h2>
    <ul>
      <li><strong>شبكة ضيوف لا شبكة المكتب.</strong> الهدف كله أن الغريب الذي يمسح الرمز لا يصل إلى ملفاتك.</li>
      <li><strong>لا تنشر الرمز على الإنترنت.</strong> فصورة على وسائل التواصل كلمة مرور تشاركها مع كل من يجد الصورة.</li>
      <li><strong>خطّط لتغيير كلمة المرور.</strong> احتفظ بملف التصميم ليكون الرمز الجديد خمس دقائق لا إعادة تصميم. واطبع على بطاقة قابلة للاستبدال لا على حائط مطلي.</li>
      <li><strong>أوقف شبكة الضيوف بعد الفعالية.</strong> فيتوقف الرمز المطبوع عن العمل دون أن تجمع البطاقات.</li>
      <li><strong>لا ترمّز شبكة لا تملكها.</strong> استأذن المالك أولًا، حتى في مكتب مستأجر.</li>
    </ul>

    <h2 id="print">الطباعة والمكان</h2>
    <p>يحمل رمز الواي فاي نصًا قليلًا جدًا، فيبقى النمط مفتوحًا ويُمسح بسهولة. ومع ذلك اطبعه بحجم يكفي لقراءته من موضع وقوف الضيف:</p>
    <ul>
      <li>3 سم على الأقل على بطاقة طاولة، و6&ndash;8 سم للافتة حائط.</li>
      <li>أسود على أبيض، مع هامش أبيض واضح حول الرمز.</li>
      <li>ورق مطفي أو تغليف مطفي. فاللمعان يعكس أضواء السقف إلى الكاميرا.</li>
      <li>أبقِه مستويًا؛ فالبطاقة الملتفة حول زجاجة أو حامل منحنٍ أصعب مسحًا بكثير.</li>
      <li>أضف سطرًا واحدًا: اسم الشبكة، وكلمة المرور بخط صغير، فلا يعلق أحد عندما ترفض الكاميرا.</li>
    </ul>
    <p>أماكن جيدة: حامل على الطاولة، والمنضدة، وبطاقة مغلّفة في غرفة ضيف، ولافتة صغيرة عند الباب. وكل مكان ينتظر فيه الضيف مكان مناسب؛ أما رمز على ظهر قائمة لا يقلبها أحد فليس كذلك.</p>

    <h2 id="trouble">عندما لا يستطيع الضيف الاتصال</h2>
    <ul>
      <li><strong>نوع حماية خاطئ.</strong> يجب كتابة WPA2 وWPA3 على هيئة <code>WPA</code>، واختيار <code>WEP</code> يجعل الهواتف الحديثة تفشل.</li>
      <li><strong>الاسم غير مطابق.</strong> قارنه بصفحة إعدادات الراوتر لا بذاكرتك.</li>
      <li><strong>شبكات المؤسسات.</strong> الشبكات التي تطلب اسم مستخدم مع كلمة المرور لا تحملها هذه الصيغة، وعلى الضيوف كتابة بياناتهم.</li>
      <li><strong>الراوتر يحدّ الأجهزة.</strong> بعض الراوترات تحدّ عدد المتصلين أو تتطلب موافقة المالك على كل جهاز.</li>
      <li><strong>البطاقة صغيرة أو لامعة أو مجعّدة.</strong> أعد المسح من أقرب أو اطبع نسخة مطفية أكبر.</li>
    </ul>
""",
            "faq": [
                ("هل ينضم آيفون وأندرويد إلى الشبكة من رمز الواي فاي؟",
                 "يتعرف آيفون على الرمز في تطبيق الكاميرا من iOS 11 فما بعده. ويتعامل أندرويد معه في الكاميرا وفي ماسح الإعدادات السريعة من Android 10. وقد تحتاج الإصدارات الأقدم تطبيق مسح مجانيًا، ولهذا يستحق حفظ كلمة المرور المطبوعة."),
                ("هل يمكن استخدام رمز الواي فاي دون إذن؟",
                 "نعم. فمن يراه يستطيع الانضمام، ويحتفظ الهاتف بكلمة المرور بعدها. تعامل مع البطاقة المطبوعة ككلمة مرور، واستخدم شبكة ضيوف يمكنك إيقافها."),
                ("لماذا يتصل الرمز لكن لا تُفتح أي صفحة؟",
                 "هذه عادةً صفحة الشروط: تسمح الشبكة بالاتصال ثم تطلب الموافقة على صفحة. لا خطأ في الرمز، لكن يجب أن تذكر البطاقة هذه الخطوة الإضافية."),
            ],
        },
    },
]
