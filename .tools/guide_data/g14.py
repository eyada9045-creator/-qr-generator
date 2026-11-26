# Guide 14 - static and dynamic QR codes.
GUIDES = [
    {
        "slug": "static-vs-dynamic-qr-codes",
        "gen": None,
        "cat_en": "Choosing",
        "cat_ar": "الاختيار",
        "card_en": "Can you change the link after printing? What a redirect service really costs.",
        "card_ar": "هل يمكنك تغيير الرابط بعد الطباعة؟ وما تكلّفه خدمة إعادة التوجيه حقًا.",
        "cta_en": "Make a free static code",
        "cta_ar": "أنشئ رمزًا ثابتًا مجانيًا",
        "read": 8,
        "qr": {
            "text": "https://blue-fig.example/menu",
            "text_ar": "https://blue-fig.example/menu",
            "alt_en": "A static QR code that contains its final address",
            "alt_ar": "رمز QR ثابت يحتوي عنوانه النهائي",
            "cap_en": ("<strong>A static code.</strong> The address is written into the pattern, so "
                       "this code will open exactly this page for as long as the page exists &mdash; "
                       "and nothing else, ever."),
            "cap_ar": ("<strong>رمز ثابت.</strong> العنوان مكتوب داخل النمط، فيفتح هذا الرمز هذه "
                       "الصفحة بالضبط ما دامت الصفحة موجودة &mdash; ولا شيء غيرها أبدًا."),
        },
        "en": {
            "title": "Static vs dynamic QR code: which one should you choose?",
            "desc": ("Static codes hold the content; dynamic codes hold a redirect. Which one to "
                     "print, what a subscription really buys, and the risk of a dead short link."),
            "lede": ("Every QR service sells the same two products under different names, and the "
                     "difference matters more than the price: one puts your content inside the "
                     "picture, the other puts a redirect there. Understanding that one sentence "
                     "saves you from the most expensive mistake in printed QR codes."),
            "body": """
    <h2 id="static">A static code holds the content</h2>
    <p>Scan a static code and the phone reads the text directly from the pattern: the URL, the WiFi password, the phone number. Nothing is looked up anywhere, and no company sits between the scan and the destination.</p>
    <ul>
      <li><strong>It never expires,</strong> because there is nothing to expire. A static code printed today works in ten years if the page it points to still exists.</li>
      <li><strong>It works offline,</strong> in a basement or on a plane, because the phone decodes the picture itself.</li>
      <li><strong>It cannot be edited.</strong> The content is frozen into the print. New address, new print.</li>
      <li><strong>It cannot report scans.</strong> There is no server in the loop, so nobody can count who scanned it.</li>
    </ul>
    <p>That is what every generator on this site produces, and for business cards, WiFi signs, menu stands and product labels it is the right choice.</p>

    <h2 id="dynamic">A dynamic code holds a redirect</h2>
    <p>A dynamic code contains a short address on the provider's domain, for example <code>qr.provider.example/x7f2</code>. That address forwards to whatever destination the account owner has set in a dashboard. Change the destination and the printed code still works.</p>
    <p>That is genuinely useful for a campaign page that moves, a menu that changes weekly, or a print run you cannot afford to repeat. It is also how tracking works: the provider counts the redirect, so it can tell you how many scans a poster got and roughly where.</p>

    <h2 id="compare">Side by side</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th></th><th>Static</th><th>Dynamic</th></tr></thead>
        <tbody>
          <tr><td>Cost</td><td>Free, forever</td><td>Usually a subscription</td></tr>
          <tr><td>Depends on a company staying online</td><td>No</td><td>Yes</td></tr>
          <tr><td>Edit the destination later</td><td>No</td><td>Yes</td></tr>
          <tr><td>Scan counts and locations</td><td>No</td><td>Yes, roughly</td></tr>
          <tr><td>Privacy of the scanner</td><td>Complete</td><td>The provider sees every scan</td></tr>
          <tr><td>Works if the provider shuts down</td><td>Yes</td><td>No &mdash; every printed code dies</td></tr>
          <tr><td>Size of the pattern</td><td>Smaller for the same content</td><td>Smaller still: the address is short</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="risk">The risk nobody mentions at sign-up</h2>
    <p>A dynamic code is a promise that a company will keep a redirect alive. When that company is acquired, changes its pricing or closes, the redirects stop and every printed code becomes a dead end &mdash; on packaging, on signage, on 10,000 business cards.</p>
    <p>Before paying for a dynamic code, ask three questions: what happens to my codes if I stop paying, can I export a list of them, and on which domain do they live? If the answers are "they stop", "no" and "our domain", you are renting your print run.</p>

    <h2 id="hybrid">The hybrid: your own short link</h2>
    <p>You can get most of the benefit without a subscription. Register a short address on your own domain &mdash; <code>yourdomain.com/menu</code> &mdash; and make it redirect to wherever the menu currently lives. Put the static code for that address on the table.</p>
    <ul>
      <li><strong>You own the redirect,</strong> so no third party can switch it off.</li>
      <li><strong>You can change the destination</strong> as often as you like.</li>
      <li><strong>Your own analytics</strong> count the visits, without handing scan data to a QR company.</li>
      <li><strong>The code stays static,</strong> so it still works if your site has a bad day, as long as the redirect target is up.</li>
    </ul>
    <p>The cost is a domain and five minutes of setup, plus the discipline to keep the redirect alive. That is the honest version of "dynamic".</p>

    <h2 id="choose">How to choose</h2>
    <ol>
      <li><strong>Will the destination change within the life of the print?</strong> If no, use a static code. Most print does not change.</li>
      <li><strong>Do you need scan counts?</strong> If yes, use your own short link rather than a subscription.</li>
      <li><strong>Is the print expensive or long-lived?</strong> Signage, packaging and vehicles deserve a redirect you control.</li>
      <li><strong>Is the content sensitive?</strong> A WiFi password or a personal contact should stay static and local, with no provider logging every scan.</li>
    </ol>

    <h2 id="myth">One myth to drop</h2>
    <p>"Dynamic codes look better" is not true. A dynamic code is usually a shorter address, which makes a slightly cleaner pattern, but a static code for a short address looks identical. The difference is who controls the destination, not how the squares look.</p>
""",
            "faq": [
                ("Static vs dynamic QR code - which is better for print?",
                 "For anything printed, a static code is usually better: it holds the content itself, needs no subscription and keeps working. Choose a dynamic code only when you really must change the destination later."),
                ("Can a static code be edited if I make a mistake?",
                 "No. If the address is wrong, make a new code and reprint. Check the address on a phone before printing, every time."),
                ("Do dynamic codes stop working if I cancel?",
                 "With most providers, yes: the redirect is the product, so cancelling switches it off. Check the terms before you print anything long-lived."),
                ("Does a static code work without internet?",
                 "The code is read without internet, but a link still needs a connection to open. A WiFi or contact card code works fully offline because the phone uses the data locally."),
            ],
        },
        "ar": {
            "title": "الرموز الثابتة والديناميكية: ما الفرق",
            "desc": "الرمز الثابت يحمل المحتوى، والديناميكي يحمل إعادة توجيه. أيّهما تطبع، وماذا يشتري الاشتراك فعلًا، وخطر الرابط المختصر الذي يموت بعد سنة.",
            "lede": ("كل خدمة رموز QR تبيع المنتجين نفسيهما بأسماء مختلفة، والفرق أهم من السعر: "
                     "أحدهما يضع محتواك داخل الصورة، والآخر يضع إعادة توجيه. وفهم هذه الجملة ينجّيك "
                     "من أغلى خطأ في الرموز المطبوعة."),
            "body": """
    <h2 id="static">الرمز الثابت يحمل المحتوى</h2>
    <p>امسح رمزًا ثابتًا فيقرأ الهاتف النص من النمط مباشرة: الرابط أو كلمة مرور الواي فاي أو رقم الهاتف. ولا يُبحث عن شيء في أي مكان، ولا تقف شركة بين المسح والوجهة.</p>
    <ul>
      <li><strong>لا تنتهي صلاحيته،</strong> فلا شيء ينتهي. والرمز المطبوع اليوم يعمل بعد عشر سنوات إن كانت صفحته ما زالت موجودة.</li>
      <li><strong>يعمل دون إنترنت،</strong> في قبو أو على متن طائرة، لأن الهاتف يفكّ الصورة بنفسه.</li>
      <li><strong>لا يمكن تعديله.</strong> المحتوى مجمّد في الطبعة. عنوان جديد يعني طبعة جديدة.</li>
      <li><strong>لا يستطيع الإبلاغ عن المسحات.</strong> فلا خادم في الحلقة، ولا أحد يستطيع عدّ من مسحه.</li>
    </ul>
    <p>وهذا ما ينتجه كل مولّد في هذا الموقع، وهو الخيار الصحيح لبطاقات العمل ولافتات الواي فاي وحوامل القوائم وملصقات المنتجات.</p>

    <h2 id="dynamic">الرمز الديناميكي يحمل إعادة توجيه</h2>
    <p>يحتوي الرمز الديناميكي عنوانًا قصيرًا على نطاق المزوّد، مثل <code>qr.provider.example/x7f2</code>. ويحوّل ذلك العنوان إلى الوجهة التي حددها صاحب الحساب في لوحة تحكم. فتغيّر الوجهة ويبقى الرمز المطبوع يعمل.</p>
    <p>وهذا مفيد فعلًا لصفحة حملة تنتقل، أو قائمة تتغير أسبوعيًا، أو طبعة لا تستطيع تكرارها. وهو أيضًا طريقة التتبّع: يعدّ المزوّد إعادات التوجيه، فيخبرك كم مسحة حصل عليها ملصق ما وأين تقريبًا.</p>

    <h2 id="compare">مقارنة مباشرة</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th></th><th>ثابت</th><th>ديناميكي</th></tr></thead>
        <tbody>
          <tr><td>التكلفة</td><td>مجاني إلى الأبد</td><td>اشتراك عادةً</td></tr>
          <tr><td>يعتمد على بقاء شركة متاحة</td><td>لا</td><td>نعم</td></tr>
          <tr><td>تعديل الوجهة لاحقًا</td><td>لا</td><td>نعم</td></tr>
          <tr><td>عدّ المسحات ومواقعها</td><td>لا</td><td>نعم، تقريبًا</td></tr>
          <tr><td>خصوصية من يمسح</td><td>كاملة</td><td>المزوّد يرى كل مسحة</td></tr>
          <tr><td>يعمل إن أغلقت الشركة</td><td>نعم</td><td>لا &mdash; تموت كل الرموز المطبوعة</td></tr>
          <tr><td>حجم النمط</td><td>أصغر للمحتوى نفسه</td><td>أصغر كذلك: العنوان قصير</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="risk">الخطر الذي لا يذكره أحد عند التسجيل</h2>
    <p>الرمز الديناميكي وعدٌ بأن شركة ستبقي إعادة توجيه حيّة. فحين تُشترى تلك الشركة أو تغيّر أسعارها أو تُغلق، تتوقف إعادات التوجيه ويصبح كل رمز مطبوع طريقًا مسدودًا &mdash; على العبوات واللافتات وعشرة آلاف بطاقة عمل.</p>
    <p>وقبل أن تدفع مقابل رمز ديناميكي اسأل ثلاثة أسئلة: ماذا يحدث لرموزي إن توقفت عن الدفع؟ وهل أستطيع تصدير قائمتها؟ وعلى أي نطاق تعيش؟ فإن كانت الأجوبة «تتوقف» و«لا» و«نطاقنا»، فأنت تستأجر طبعتك ولا تملك منها شيئًا بعد انتهاء الاشتراك.</p>

    <h2 id="hybrid">الحل الوسط: رابطك القصير الخاص</h2>
    <p>تستطيع الحصول على معظم الفائدة دون اشتراك. سجّل عنوانًا قصيرًا على نطاقك &mdash; <code>yourdomain.com/menu</code> &mdash; واجعله يحوّل إلى حيث توجد القائمة حاليًا. وضع الرمز الثابت لذلك العنوان على الطاولة.</p>
    <ul>
      <li><strong>أنت تملك إعادة التوجيه،</strong> فلا يستطيع طرف ثالث إيقافها.</li>
      <li><strong>تستطيع تغيير الوجهة</strong> كما تشاء.</li>
      <li><strong>تحليلاتك الخاصة</strong> تعدّ الزيارات، دون تسليم بيانات المسح لشركة رموز.</li>
      <li><strong>يبقى الرمز ثابتًا،</strong> فيعمل حتى لو تعطّل موقعك يومًا، ما دامت وجهة إعادة التوجيه متاحة.</li>
    </ul>
    <p>والتكلفة نطاق وخمس دقائق إعداد، والانضباط في إبقاء إعادة التوجيه حيّة. وهذا هو الصدق في كلمة «ديناميكي».</p>

    <h2 id="choose">كيف تختار</h2>
    <ol>
      <li><strong>هل ستتغير الوجهة خلال عمر الطبعة؟</strong> إن كان الجواب لا فاستخدم رمزًا ثابتًا. ومعظم المطبوعات لا تتغير.</li>
      <li><strong>هل تحتاج عدّ المسحات؟</strong> إن نعم فاستخدم رابطك القصير لا اشتراكًا.</li>
      <li><strong>هل الطبعة مكلفة أو طويلة العمر؟</strong> اللافتات والعبوات والسيارات تستحق إعادة توجيه تملكها.</li>
      <li><strong>هل المحتوى حساس؟</strong> كلمة مرور واي فاي أو بطاقة تواصل شخصية يجب أن تبقى ثابتة ومحلية، بلا مزوّد يسجّل كل مسحة.</li>
    </ol>

    <h2 id="myth">خرافة واحدة تخلّص منها</h2>
    <p>«الرموز الديناميكية أجمل» غير صحيح. فالرمز الديناميكي عادةً عنوان أقصر، فيعطي نمطًا أنظف قليلًا، لكن رمزًا ثابتًا لعنوان قصير يبدو مطابقًا. والفرق في من يتحكم بالوجهة، لا في شكل المربعات.</p>
    <h2 id="when-paid-ar">متى يكون الاشتراك مبررًا</h2>
    <p>هناك حالات يستحق فيها الاشتراك ثمنه: حملة على لوحات في عدة مدن تحتاج تعديل الوجهة أسبوعيًا، أو فريق لا يستطيع إعداد نطاق وإعادة توجيه، أو حاجة إلى تقارير مسحات جاهزة تُعرض على عميل. وحتى في هذه الحالات اسأل عن تصدير الرموز وعن النطاق قبل الدفع، واحتفظ بجدول تملكه فيه كل وجهة وكل رمز. واطلب من المزوّد كتابة سياسة الإغلاق في العقد، لا في صفحة أسئلة شائعة تتغير. وإن رفض المزوّد ذلك، فاعلم أنك تشتري خدمة مؤقتة لا بنية تحتية.</p>
""",
            "faq": [
                ("هل يمكن تعديل رمز ثابت إن أخطأت؟",
                 "لا. فإن كان العنوان خطأ فأنشئ رمزًا جديدًا وأعد الطباعة. وتحقق من العنوان على هاتف قبل الطباعة في كل مرة."),
                ("هل تتوقف الرموز الديناميكية إن ألغيت الاشتراك؟",
                 "مع معظم المزوّدين نعم: فإعادة التوجيه هي المنتج، وإلغاء الاشتراك يوقفها. اقرأ الشروط قبل طباعة أي شيء طويل العمر."),
                ("هل يعمل الرمز الثابت دون إنترنت؟",
                 "يُقرأ الرمز دون إنترنت، لكن الرابط نفسه يحتاج اتصالًا ليفتح. أما رمز الواي فاي أو بطاقة التواصل فيعمل كاملًا دون اتصال لأن الهاتف يستخدم البيانات محليًا."),
            ],
        },
    },
]
