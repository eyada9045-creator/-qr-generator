# Guide 6 - a QR code for a Google Maps location.
GUIDES = [
    {
        "slug": "google-maps-qr-code",
        "gen": "location",
        "cat_en": "Places",
        "cat_ar": "الأماكن",
        "card_en": "Send guests straight to your pin, with directions already loaded.",
        "card_ar": "أرسل الضيوف إلى موقعك مباشرةً مع الاتجاهات جاهزة.",
        "cta_en": "Open the location generator",
        "cta_ar": "افتح مولّد المواقع",
        "read": 7,
        "qr": {
            "text": "https://www.google.com/maps/search/?api=1&query=25.1972,55.2744",
            "text_ar": "https://www.google.com/maps/search/?api=1&query=25.1972,55.2744",
            "alt_en": "A QR code that opens a Google Maps location at the Burj Khalifa",
            "alt_ar": "رمز QR يفتح موقعًا على خرائط Google عند برج خليفة",
            "cap_en": ("<strong>Coordinates, not a search phrase.</strong> This code opens Google "
                       "Maps at 25.1972, 55.2744 &mdash; the Burj Khalifa &mdash; so there is nothing "
                       "for the guest to choose. A place name would have been ambiguous; a pair of "
                       "coordinates never is."),
            "cap_ar": ("<strong>إحداثيات لا عبارة بحث.</strong> يفتح هذا الرمز خرائط Google عند "
                       "25.1972، 55.2744 &mdash; برج خليفة &mdash; فلا يبقى للضيف ما يختاره. فاسم "
                       "المكان قد يكون ملتبسًا، أما زوج الإحداثيات فلا."),
        },
        "en": {
            "title": "Google Maps QR code: send people to the pin",
            "desc": ("Send customers to the right pin instead of an ambiguous search result. How to "
                     "get the map link, what guests see, and where to print it."),
            "lede": ("A location code looks trivial until you test it: the guest scans, a map loads "
                     "somewhere near your street, and they give up. The difference between a code "
                     "that works and one that frustrates is the exact link behind it. This guide "
                     "builds a link that lands on your door."),
            "body": """
    <h2 id="destinations">Decide what the code should open</h2>
    <ul>
      <li><strong>A place pin</strong> for a shop, clinic or studio that has a Google Business Profile. The map opens on your listing with reviews, hours and a Directions button.</li>
      <li><strong>Raw coordinates</strong> for anything without a listing: a car park entrance, a delivery bay, a picnic spot, a temporary venue. Coordinates have no ambiguity and no competition from a business with a similar name.</li>
      <li><strong>A directions link</strong> from the customer's current position. This is a different, longer address and only works while a map app can plan a route, so it suits invitations more than shopfronts.</li>
    </ul>
    <p>For most printed material, coordinates or your own listing is the right choice. Avoid a plain search phrase if you can: <code>maps.google.com/?q=Al Noor Cafe</code> shows every cafe with a similar name and lets the customer pick the wrong one.</p>

    <h2 id="get-link">Get a link that actually lands on your door</h2>
    <ol>
      <li>Open Google Maps and find your exact building, not the nearest main road.</li>
      <li>Long-press the spot to drop a pin, or use your Business Profile listing.</li>
      <li>Copy the coordinates from the place panel, or use Share and copy the link.</li>
      <li>Test the link in a private browser window on a phone. This is the only check that counts.</li>
    </ol>
    <p>The form that survives best is <code>https://www.google.com/maps/search/?api=1&amp;query=25.1972,55.2744</code>. It works in a browser and in the app, it needs no login, and it does not expire. Shortened links from third-party services are the ones that rot after a year and take your printed codes with them.</p>

    <h2 id="make-it">Make the code</h2>
    <ol>
      <li>Open the <a href="/#gen-location">location generator</a>.</li>
      <li>Paste the map link, or type the address if you prefer a search link.</li>
      <li>Choose a plain dark colour. A map link is a short address, so the pattern stays open and scans easily even on a small card.</li>
      <li>Download the SVG for print, the PNG for a website or a message.</li>
      <li>Scan it with two phones, once with the Maps app installed and once without.</li>
    </ol>

    <h2 id="what-happens">What the guest sees</h2>
    <p>On a phone with Google Maps installed, the link opens the app at the pin, with a card showing the place and a Directions button. On a phone without the app, it opens in the browser, and the site may suggest installing the app or ask about cookies first.</p>
    <p>Either path needs a data connection. A location code does not work offline, so do not rely on it as the only way to find a venue in an area with weak signal: put the street address in text beside the code.</p>

    <h2 id="places">Where a location code earns its place</h2>
    <ul>
      <li><strong>A hotel welcome card</strong> with your building, so a taxi driver can be shown the pin.</li>
      <li><strong>An event ticket or invitation</strong>, especially for a venue with a name that repeats across the city.</li>
      <li><strong>A delivery note or van</strong> so a customer can find the depot.</li>
      <li><strong>A parking or site entrance sign</strong>, where the pin should mark the gate rather than the building behind it.</li>
      <li><strong>A flyer for a market stall</strong>, where the stall moves and the map link is the only reliable instruction.</li>
    </ul>

    <h2 id="remote">Addresses that do not work well</h2>
    <p>In new districts, industrial estates and rural areas, a street address may not exist in any map. Two options: drop a pin on the exact gate and use its coordinates, or add a Plus Code, which every Google map shows for the selected place. Write the Plus Code in text under the code as well, because it is the one thing a person can read over the phone when a driver is lost.</p>
    <p>Also state the landmark. "Opposite the blue mosque, second gate" costs one line and saves three phone calls.</p>

    <h2 id="mistakes">Mistakes that send people to the wrong place</h2>
    <ul>
      <li><strong>Pinning the street, not the door.</strong> On a long road, the difference is a five-minute walk in the heat.</li>
      <li><strong>A duplicate listing.</strong> Businesses with two Google listings often have one with the old address. Check which link you copied.</li>
      <li><strong>A short link from a service you do not control.</strong> If it expires, every printed code dies at once.</li>
      <li><strong>Testing only on your own phone.</strong> Your phone already knows your business; a stranger's does not.</li>
      <li><strong>Sadly, no direction text.</strong> A code with no written address fails for anyone without a working camera or data.</li>
    </ul>
""",
            "faq": [
                ("Does the code work without the Google Maps app?",
                 "Yes, it opens in a mobile browser. Without data it does not work at all, which is why the street address should also be printed in words."),
                ("Can I change the location later?",
                 "Only by making a new code, unless you point it at a redirect you own. For a venue that changes often, use a short link on your own domain."),
                ("Are coordinates better than my business name?",
                 "Coordinates are exact and cannot be confused with a similar business. A business name is friendlier to read but risks landing on a competitor with a near-identical name."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR لموقع على خرائط Google",
            "desc": "أرسل العملاء إلى الدبوس الصحيح لا إلى نتيجة بحث ملتبسة: كيف تحصل على رابط الخريطة، وما يراه الضيف عند المسح، وأين تطبع الرمز ليعمل.",
            "lede": ("رمز الموقع يبدو بسيطًا حتى تختبره: يمسح الضيف، فتُفتح خريطة في مكان قريب من "
                     "شارعك، ثم يستسلم. والفرق بين رمز يعمل ورمز يُغضب هو الرابط الدقيق خلفه. هذا "
                     "الدليل يبني رابطًا يهبط على بابك."),
            "body": """
    <h2 id="destinations">قرّر ما يجب أن يفتحه الرمز</h2>
    <ul>
      <li><strong>دبوس مكان</strong> لمتجر أو عيادة أو استوديو له ملف على Google Business. تُفتح الخريطة على نشاطك مع التقييمات والساعات وزر الاتجاهات.</li>
      <li><strong>إحداثيات خام</strong> لأي شيء بلا ملف: مدخل موقف سيارات، أو بوابة توصيل، أو مكان نزهة، أو قاعة مؤقتة. فالإحداثيات لا التباس فيها ولا منافسة من نشاط باسم مشابه.</li>
      <li><strong>رابط اتجاهات</strong> من موقع العميل الحالي. وهذا عنوان مختلف وأطول، ويعمل فقط حين يستطيع تطبيق الخرائط تخطيط مسار، فيناسب الدعوات أكثر من واجهات المحلات.</li>
    </ul>
    <p>ولمعظم المطبوعات، الإحداثيات أو ملفك الخاص هو الخيار الصحيح. وتجنّب عبارة بحث مجردة إن أمكن: فـ<code>maps.google.com/?q=Al Noor Cafe</code> يعرض كل مقهى باسم قريب ويترك العميل يختار الخطأ.</p>

    <h2 id="get-link">احصل على رابط يهبط على بابك فعلًا</h2>
    <ol>
      <li>افتح خرائط Google وابحث عن مبناك بالضبط، لا عن أقرب طريق رئيسي.</li>
      <li>اضغط مطولًا على النقطة لإسقاط دبوس، أو استخدم ملف نشاطك.</li>
      <li>انسخ الإحداثيات من لوحة المكان، أو استخدم مشاركة وانسخ الرابط.</li>
      <li>اختبر الرابط في نافذة تصفح خاصة على هاتف. فهذا الفحص الوحيد الذي يُعتد به.</li>
    </ol>
    <p>والصيغة الأكثر صمودًا هي <code>https://www.google.com/maps/search/?api=1&amp;query=25.1972,55.2744</code>. فهي تعمل في المتصفح وفي التطبيق، ولا تحتاج تسجيل دخول، ولا تنتهي صلاحيتها. أما الروابط المختصرة من خدمات خارجية فهي التي تتعطّل بعد عام وتأخذ رموزك المطبوعة معها.</p>

    <h2 id="make-it">أنشئ الرمز</h2>
    <ol>
      <li>افتح <a href="/?lang=ar#gen-location">مولّد المواقع</a>.</li>
      <li>الصق رابط الخريطة، أو اكتب العنوان إن كنت تفضّل رابط بحث.</li>
      <li>اختر لونًا داكنًا بسيطًا. فرابط الخريطة عنوان قصير، فيبقى النمط مفتوحًا ويُمسح بسهولة حتى على بطاقة صغيرة.</li>
      <li>نزّل SVG للطباعة وPNG للموقع أو الرسائل.</li>
      <li>امسحه بهاتفين، مرة بتطبيق الخرائط مثبتًا ومرة بدونه.</li>
    </ol>

    <h2 id="what-happens">ما يراه الضيف</h2>
    <p>على هاتف فيه تطبيق خرائط Google يفتح الرابط التطبيق عند الدبوس، مع بطاقة تعرض المكان وزر الاتجاهات. وعلى هاتف بلا تطبيق يُفتح في المتصفح، وقد يقترح الموقع تثبيت التطبيق أو يسأل عن ملفات تعريف الارتباط أولًا.</p>
    <p>والمساران يحتاجان اتصال بيانات. فررمز الموقع لا يعمل دون إنترنت، فلا تعتمد عليه وحده للوصول إلى قاعة في منطقة ضعيفة التغطية: اكتب عنوان الشارع نصًا بجوار الرمز.</p>

    <h2 id="places">أين يستحق رمز الموقع مكانه</h2>
    <ul>
      <li><strong>بطاقة ترحيب في فندق</strong> تحمل مبناك، ليُعرض الدبوس على سائق التاكسي.</li>
      <li><strong>تذكرة فعالية أو دعوة</strong>، خصوصًا لقاعة يتكرر اسمها في المدينة.</li>
      <li><strong>إشعار توصيل أو سيارة</strong> ليصل العميل إلى المستودع.</li>
      <li><strong>لافتة مدخل موقف أو موقع</strong>، حيث يجب أن يحدد الدبوس البوابة لا المبنى خلفها.</li>
      <li><strong>منشور كشك في سوق</strong>، حيث ينتقل الكشك ويبقى رابط الخريطة هو الإرشاد الموثوق.</li>
    </ul>

    <h2 id="remote">عناوين لا تعمل جيدًا</h2>
    <p>في الأحياء الجديدة والمناطق الصناعية والريفية قد لا يوجد عنوان شارع في أي خريطة. ولك خياران: أسقط دبوسًا على البوابة بالضبط واستخدم إحداثياته، أو أضف رمز Plus Code الذي تعرضه كل خريطة Google للمكان المحدد. واكتب رمز Plus Code نصًا تحت الرمز أيضًا، فهو الشيء الوحيد الذي يستطيع إنسان قراءته عبر الهاتف حين يضيع سائق.</p>
    <p>واذكر علامة مميزة أيضًا. «مقابل المسجد الأزرق، البوابة الثانية» يكلّف سطرًا ويوفر ثلاث مكالمات.</p>

    <h2 id="mistakes">أخطاء ترسل الناس إلى المكان الخطأ</h2>
    <ul>
      <li><strong>تثبيت الشارع لا الباب.</strong> على شارع طويل، الفرق مسيرة خمس دقائق في الحر.</li>
      <li><strong>ملف مكرر.</strong> الأنشطة التي لها ملفان على Google كثيرًا ما يحمل أحدهما العنوان القديم. تحقق من الرابط الذي نسخته.</li>
      <li><strong>رابط مختصر من خدمة لا تملكها.</strong> فإن انتهى تعطّلت كل الرموز المطبوعة دفعة واحدة.</li>
      <li><strong>الاختبار على هاتفك فقط.</strong> فهاتفك يعرف نشاطك مسبقًا، وهاتف الغريب لا.</li>
      <li><strong>لا نص إرشادي.</strong> الرمز بلا عنوان مكتوب يفشل مع كل من لا تعمل كاميرته أو بياناته.</li>
    </ul>
    <h2 id="driver-ar">أرسل الدبوس إلى السائق</h2>
    <p>في كثير من المدن لا يكفي اسم المكان لسائق التاكسي. وأفضل ما تفعله لضيفك أن تطبع العنوان نصًا بجوار الرمز، وأن تحتفظ خلف المنضدة بنسخة من رابط الدبوس على واتساب لترسلها عند الحاجة.</p>
    <p>وللضيوف القادمين بالسيارة أضف سطرًا عن المواقف: أقرب موقف، وهل الدخول من الشارع الخلفي. فر مز الموقع يوصلهم إلى الباب، لكنه لا يخبرهم أين يتركون السيارة.</p>
    <p>وإن كان المكان داخل مجمع كبير، فاكتب رقم البوابة والطابق على البطاقة. فالدبوس يضع الضيف في المكان، ولا يدله على المدخل الصحيح.</p>
""",
            "faq": [
                ("هل يعمل الرمز دون تطبيق خرائط Google؟",
                 "نعم، يُفتح في متصفح الهاتف. لكنه لا يعمل إطلاقًا دون بيانات، ولهذا يجب طباعة عنوان الشارع بالكلمات أيضًا."),
                ("هل أستطيع تغيير الموقع لاحقًا؟",
                 "فقط بإنشاء رمز جديد، إلا إن وجّهته إلى إعادة توجيه تملكها. وللقاعة التي تتغير كثيرًا استخدم رابطًا قصيرًا على نطاقك."),
                ("هل الإحداثيات أفضل من اسم نشاطي؟",
                 "الإحداثيات دقيقة ولا تُلتبس بنشاط مشابه. واسم النشاط أسهل قراءة لكنه قد يهبط على منافس باسم شبه مطابق."),
            ],
        },
    },
]
