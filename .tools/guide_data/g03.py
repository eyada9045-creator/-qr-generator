# Guide 3 - a QR code for a restaurant menu.
GUIDES = [
    {
        "slug": "restaurant-menu-qr-code",
        "gen": "menu",
        "cat_en": "For restaurants",
        "cat_ar": "للمطاعم",
        "card_en": "Link or text, how big to print, and one code per table if you want to learn something.",
        "card_ar": "رابط أم نص، وبأي حجم تطبع، ورمز لكل طاولة إن أردت أن تتعلم شيئًا.",
        "cta_en": "Open the menu generator",
        "cta_ar": "افتح مولّد القوائم",
        "read": 9,
        "qr": {
            "text": "https://blue-fig.example/menu?table=12",
            "text_ar": "https://blue-fig.example/menu?table=12",
            "alt_en": "A QR code for a sample restaurant menu page for table 12",
            "alt_ar": "رمز QR لصفحة قائمة مطعم تجريبية للطاولة 12",
            "cap_en": ("<strong>A sample table code.</strong> It points at a deliberately unused "
                       "<code>.example</code> address, so it will not open anything &mdash; what you "
                       "are looking at is the shape of a real one. Replace the address with your own "
                       "menu page and the code is ready."),
            "cap_ar": ("<strong>رمز طاولة نموذجي.</strong> يشير إلى عنوان <code>.example</code> غير "
                       "مستخدم عمدًا، فلن يفتح شيئًا &mdash; ما تراه هو شكل الرمز الحقيقي. استبدل "
                       "العنوان بعنوان صفحة قائمتك فيصبح الرمز جاهزًا."),
        },
        "images": [
            {"out": "easyqr/img/guides/restaurant-menu-table13.svg",
             "text": "https://blue-fig.example/menu?table=13", "px": 600},
        ],
        "en": {
            "title": "Restaurant menu QR code free: how to make one that works",
            "desc": ("What a menu code should open, how big to print it for a table, one code per "
                     "table, and the mistakes that make guests ask for a paper menu."),
            "lede": ("A menu code is not really about the code. It is about the thirty seconds after "
                     "a guest sits down: does the menu open quickly, is it readable on a phone, and "
                     "does the guest find what they came for? This guide covers the decisions that "
                     "make the difference, from what sits behind the code to the size you print."),
            "body": """
    <h2 id="what-it-opens">Decide what the code opens</h2>
    <p>Three options, in the order most restaurants should consider them:</p>
    <ul>
      <li><strong>A web page you control.</strong> Fast, works on any phone, and you can edit a price without reprinting anything. This is the right default.</li>
      <li><strong>A PDF.</strong> Fine for a wine list or an allergy sheet, poor for the main menu. On a phone a PDF opens in a viewer, may download instead of displaying, and cannot be read without pinching and dragging.</li>
      <li><strong>The menu as plain text inside the code.</strong> Works with no internet at all, but a code carrying a full menu becomes a dense grid that is hard to scan and impossible to edit. Keep it for a short daily special: <code>Today: lentil soup, grilled sea bass, fig tart</code>.</li>
    </ul>
    <p>Whichever you choose, keep a few paper menus behind the counter. A guest with a flat battery, a locked work phone or a visual impairment should never be stuck.</p>

    <h2 id="make-it">Make the code</h2>
    <ol>
      <li>Put your menu online first, at a short, stable address such as <code>yourdomain.com/menu</code>.</li>
      <li>Open that page on your own phone, logged out, on mobile data, and time how long it takes. If it is slower than about three seconds, fix the page before making the code.</li>
      <li>Copy the address from the address bar and paste it into the <a href="/#gen-menu">menu generator</a>.</li>
      <li>Download the SVG for the printer and the PNG as a spare for social posts and the website.</li>
      <li>Scan the printed proof before the full run. Always the printed proof, never the screen.</li>
    </ol>

    <h2 id="tables">Print for a table, not for a poster</h2>
    <p>A table code is read from 30&ndash;50 cm, by someone sitting down, often in warm dim light. That needs a code of about 3&ndash;4 cm across, on a stand that holds it upright and slightly tilted towards the guest.</p>
    <ul>
      <li><strong>Matte laminate.</strong> Glossy stands reflect the ceiling lights straight into the camera and are the single most common reason a table code "does not work".</li>
      <li><strong>Flat and rigid.</strong> A floppy card that curves against a salt shaker distorts the pattern.</li>
      <li><strong>A quiet zone.</strong> Leave the white margin alone. If the design needs a border, put it outside the margin, not through it.</li>
      <li><strong>One line of text.</strong> "Menu &middot; scan with your camera" tells a first-time guest what the square is for. Paper menus are not a failure; hiding the paper menus is.</li>
      <li><strong>Table number on the stand, not in the code.</strong> If the code carries the table, a guest who moves seats sees the wrong number.</li>
    </ul>

    <h2 id="per-table">One code per table, and what it buys you</h2>
    <p>Give each table its own address &mdash; <code>/menu?table=12</code> &mdash; and your web analytics can tell you which tables get used, which never do, and whether the terrace codes are scanned at all. It costs one line of print per stand and no extra work at the table.</p>
    <figure class="guide-figure">
      <img src="/img/guides/restaurant-menu-table13.svg" alt="A second sample table code, for table 13" width="600" height="600" loading="lazy">
      <figcaption><strong>The same menu, one table along.</strong> Only the number inside changes, but the pattern is completely different &mdash; which is exactly why you cannot edit a printed code by hand.</figcaption>
    </figure>

    <h2 id="updating">When prices change</h2>
    <p>A static code cannot be edited. If your menu lives on a page you control, you change the page and every printed code keeps working &mdash; that is the whole advantage of the link approach.</p>
    <p>If you must keep the same printed code while the destination changes, point the code at a redirect you own, for example <code>yourdomain.com/menu</code> rewriting to whichever page is current. Test the redirect after every change, and never let it expire: an expired redirect turns every printed code in the room into a dead end.</p>

    <h2 id="mistakes">Mistakes worth avoiding</h2>
    <ul>
      <li><strong>A scanned photo of the old menu.</strong> A JPEG of a printed page is blurry, unsearchable, and looks careless. Use real text.</li>
      <li><strong>A menu that needs wifi.</strong> If the guest cannot load it without joining your network, half of them will not bother.</li>
      <li><strong>A code stuck over the old branding.</strong> A sticker on a scratched stand signals a temporary fix. Reprint the stand when the design changes.</li>
      <li><strong>Prices missing or out of date.</strong> The fastest way to lose trust at a table is a menu without prices.</li>
      <li><strong>No fallback.</strong> Keep paper. It costs a few sheets and removes an entire category of complaint.</li>
      <li><strong>Testing only on the owner's phone.</strong> Test on an old phone with a scratched camera, because that is what a guest will hand you.</li>
    </ul>

    <h2 id="measure">Check whether it actually works</h2>
    <p>Two weeks after the stands go out, look at the numbers and ask the staff two questions: do guests still ask for a paper menu, and do they ask how to scan? A high "how do I scan?" rate usually means the stand is too small, too glossy or badly lit. A high paper-menu rate usually means the page loads slowly on mobile data.</p>
    <p>Then fix the cause, not the code. The code is almost never the problem once it scans at all.</p>
""",
            "faq": [
                ("Can I make a restaurant menu QR code for free?",
                 "Yes. The restaurant menu QR code generator is free, with no signup and no watermark, and it runs in your browser. Link a hosted PDF or web page, or type the dishes so the code works offline."),
                ("Do I need a different code for takeaway and dine-in?",
                 "Yes, if the pages differ. One code that opens a page offering both is simpler to print but adds a tap; two codes let each guest land directly where they want."),
                ("Should the code be on the table or on the door?",
                 "Both, with different jobs. The door code can show opening hours and the menu while people wait; the table code should go straight to ordering or the menu."),
                ("Is a QR menu acceptable for guests without a smartphone?",
                 "Only if you keep paper menus available. Say so on the stand &mdash; most guests will not ask, they will simply leave."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR لقائمة مطعم للطاولة",
            "desc": "ما الذي يجب أن تفتحه قائمة QR، وبأي حجم تطبعها للطاولة، ورمز لكل طاولة، والأخطاء التي تجعل الضيف يطلب قائمة ورقية بدلًا من المسح من أول يوم.",
            "lede": ("رمز القائمة ليس حديثًا عن الرمز نفسه، بل عن الثلاثين ثانية التي تلي جلوس "
                     "الضيف: هل تُفتح القائمة بسرعة؟ هل تُقرأ على الهاتف؟ هل يجد الضيف ما جاء من "
                     "أجله؟ يشرح هذا الدليل القرارات التي تصنع الفرق، من ما يقف خلف الرمز إلى الحجم "
                     "الذي تطبعه."),
            "body": """
    <h2 id="what-it-opens">قرّر ما يفتحه الرمز</h2>
    <p>ثلاثة خيارات، بالترتيب الذي يناسب معظم المطاعم:</p>
    <ul>
      <li><strong>صفحة ويب تملكها.</strong> سريعة وتعمل على أي هاتف، ويمكنك تعديل سعر دون إعادة طباعة شيء. هذا هو الخيار الافتراضي الصحيح.</li>
      <li><strong>ملف PDF.</strong> مناسب لقائمة نبيذ أو ورقة حساسية، وسيئ للقائمة الرئيسية. فعلى الهاتف يُفتح PDF في عارض، وقد يُنزَّل بدل العرض، ولا يُقرأ دون تكبير وسحب.</li>
      <li><strong>القائمة نصًا داخل الرمز.</strong> تعمل دون إنترنت إطلاقًا، لكن الرمز الذي يحمل قائمة كاملة يصبح شبكة كثيفة صعبة المسح ومستحيلة التعديل. احتفظ بهذا لطبق اليوم القصير: <code>اليوم: شوربة عدس، قاروص مشوي، تارت تين</code>.</li>
    </ul>
    <p>وأيًّا كان اختيارك، فأبقِ بضع قوائم ورقية خلف المنضدة. فالضيف الذي نفدت بطاريته أو هاتفه مقفل أو ضعيف البصر لا يجب أن يعلق.</p>

    <h2 id="make-it">أنشئ الرمز</h2>
    <ol>
      <li>انشر قائمتك أولًا على عنوان قصير ثابت مثل <code>yourdomain.com/menu</code>.</li>
      <li>افتح الصفحة على هاتفك، دون تسجيل دخول وعلى بيانات الهاتف، وقِس زمن التحميل. فإن تجاوز ثلاث ثوانٍ تقريبًا فأصلح الصفحة قبل إنشاء الرمز.</li>
      <li>انسخ العنوان من شريط العنوان والصقه في <a href="/?lang=ar#gen-menu">مولّد القوائم</a>.</li>
      <li>نزّل SVG للمطبعة وPNG نسخة احتياطية لوسائل التواصل والموقع.</li>
      <li>امسح النسخة المطبوعة قبل الطبعة الكاملة. المطبوعة دائمًا، لا الشاشة.</li>
    </ol>

    <h2 id="tables">اطبع للطاولة لا للملصق</h2>
    <p>يُقرأ رمز الطاولة من 30&ndash;50 سم، من شخص جالس، وغالبًا في إضاءة دافئة خفيفة. وهذا يحتاج رمزًا بعرض 3&ndash;4 سم على حامل يرفعه ويُميله قليلًا نحو الضيف.</p>
    <ul>
      <li><strong>تغليف مطفي.</strong> الحوامل اللامعة تعكس أضواء السقف مباشرة إلى الكاميرا، وهي السبب الأكثر شيوعًا لقول «الرمز لا يعمل».</li>
      <li><strong>مستوٍ وصلب.</strong> البطاقة المرنة التي تنحني على زجاجة ملح تُشوّه النمط.</li>
      <li><strong>منطقة هادئة.</strong> اترك الهامش الأبيض كما هو. وإن احتاج التصميم إطارًا فاجعله خارج الهامش لا خلاله.</li>
      <li><strong>سطر واحد من النص.</strong> «القائمة &middot; امسح بكاميرا هاتفك» يخبر الضيف الجديد بوظيفة المربع. القوائم الورقية ليست فشلًا؛ إخفاؤها هو الفشل.</li>
      <li><strong>رقم الطاولة على الحامل لا في الرمز.</strong> فإن حمل الرمز رقم الطاولة رأى الضيف الذي انتقل رقمًا خاطئًا.</li>
    </ul>

    <h2 id="per-table">رمز لكل طاولة، وماذا يفيدك</h2>
    <p>أعطِ كل طاولة عنوانها &mdash; <code>/menu?table=12</code> &mdash; فيخبرك تحليل الموقع أي الطاولات تُستخدم وأيها لا يُستخدم أبدًا، وهل تُمسح رموز الشرفة أصلًا. يكلّف ذلك سطر طباعة لكل حامل ولا جهدًا إضافيًا على الطاولة.</p>
    <figure class="guide-figure">
      <img src="/img/guides/restaurant-menu-table13.svg" alt="رمز طاولة نموذجي ثانٍ للطاولة 13" width="600" height="600" loading="lazy">
      <figcaption><strong>القائمة نفسها، والطاولة التالية.</strong> لا يتغير إلا الرقم داخله، لكن النمط مختلف تمامًا &mdash; ولهذا بالضبط لا يمكن تعديل رمز مطبوع يدويًا.</figcaption>
    </figure>
    <p>ولا تنجرف إلى إضافة سلاسل حملات طويلة لكل رمز. فالنص الأطول يعني مربعات أصغر، والرمز الكثيف على حامل صغير هو الذي يفشل في الإضاءة الخفيفة. معامل واحد قصير يكفي.</p>

    <h2 id="updating">عندما تتغير الأسعار</h2>
    <p>الرمز الثابت لا يُعدَّل. وإن كانت قائمتك على صفحة تملكها فغيّر الصفحة، وتبقى كل الرموز المطبوعة تعمل &mdash; وهذا هو كل ما يمنحه أسلوب الرابط.</p>
    <p>وإن كان لا بد من إبقاء الرمز المطبوع نفسه مع تغيّر الوجهة، فوجّه الرمز إلى إعادة توجيه تملكها، مثل <code>yourdomain.com/menu</code> التي تشير إلى الصفحة الحالية. اختبر إعادة التوجيه بعد كل تغيير ولا تدعها تنتهي: فإعادة توجيه منتهية تحوّل كل رمز مطبوع في القاعة إلى طريق مسدود.</p>

    <h2 id="mistakes">أخطاء تجنّبها</h2>
    <ul>
      <li><strong>صورة ممسوحة للقائمة القديمة.</strong> صورة JPEG لصفحة مطبوعة ضبابية وغير قابلة للبحث وتبدو إهمالًا. استخدم نصًا حقيقيًا.</li>
      <li><strong>قائمة تحتاج واي فاي.</strong> إن لم يستطع الضيف تحميلها دون الانضمام إلى شبكتك فسيتخلى نصفهم عن المحاولة.</li>
      <li><strong>رمز ملصق فوق الشعار القديم.</strong> الملصق على حامل مخدوش يعني حلًا مؤقتًا. أعد طباعة الحامل عند تغيّر التصميم.</li>
      <li><strong>أسعار ناقصة أو قديمة.</strong> أسرع طريق لفقدان الثقة على الطاولة قائمة بلا أسعار.</li>
      <li><strong>لا بديل.</strong> أبقِ الورق. يكلّف بضع ورقات ويزيل صنفًا كاملًا من الشكاوى.</li>
      <li><strong>الاختبار على هاتف المالك فقط.</strong> اختبر على هاتف قديم بكاميرا مخدوشة، فهذا ما سيمدّه الضيف إليك.</li>
    </ul>

    <h2 id="measure">تحقّق من أنه يعمل فعلًا</h2>
    <p>بعد أسبوعين من نشر الحوامل، انظر في الأرقام واسأل الفريق سؤالين: هل ما زال الضيوف يطلبون قائمة ورقية؟ وهل يسألون كيف يمسحون؟ فكثرة سؤال «كيف أمسح؟» تعني عادةً أن الحامل صغير أو لامع أو إضاءته سيئة. وكثرة طلب الورق تعني عادةً أن الصفحة تُحمَّل ببطء على بيانات الهاتف.</p>
    <p>ثم أصلح السبب لا الرمز. فالرمز نادرًا ما يكون المشكلة إن كان يُمسح أصلًا.</p>
""",
            "faq": [
                ("هل أحتاج رمزًا مختلفًا للتوصيل والجلوس في المطعم؟",
                 "نعم إن اختلفت الصفحتان. فالرمز الواحد الذي يفتح صفحة تعرض الخيارين أسهل طباعة لكنه يضيف لمسة، والرمزان يوصلان كل ضيف مباشرة إلى ما يريد."),
                ("هل يكون الرمز على الطاولة أم على الباب؟",
                 "كلاهما، بمهمتين مختلفتين. فر رمز الباب يعرض ساعات العمل والقائمة أثناء الانتظار، ورمز الطاولة يجب أن يوصل مباشرة إلى الطلب أو القائمة."),
                ("هل قائمة QR مقبولة لضيف بلا هاتف ذكي؟",
                 "فقط إن أبقيت قوائم ورقية متاحة. واكتب ذلك على الحامل &mdash; فمعظم الضيوف لن يسألوا، بل سيغادرون."),
            ],
        },
    },
]
