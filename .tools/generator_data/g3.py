"""Generator page copy: location, event, restaurant menu, coupon."""

GEN = [
    {
        "id": "location",
        "slug": {"en": "google-maps-qr-code-generator", "ar": "google-maps-qr-code"},
        "guide": {"en": "google-maps-qr-code", "ar": "google-maps-qr-code"},
        "related": ["review", "vcard", "menu"],
        "en": {
            "title": "Google Maps QR Code Generator - Free Directions Code",
            "desc": "Send people straight to your door with a QR code that opens Google Maps. Free, no signup, works in every map app, with PNG, SVG and PDF downloads.",
            "h1": "Google Maps QR Code Generator",
            "h2": "Where a location code helps",
            "lede": "A scan opens your exact spot in a maps app with the route already started. No address to mistype, no pin dropped in the wrong street.",
            "paras": [
                "This is the code for a shop door, a delivery note, a wedding invitation, a parking sign or a market stall that is hard to find. Maps coordinates are precise, so the visitor lands on your entrance rather than on the middle of the street.",
                "Paste a Google Maps link, or type coordinates as latitude and longitude. The code is read by whatever map app the phone uses, which matters in places where Google Maps is not the default. If your business moves, the old code still points at the old place, so reprint rather than reuse.",
            ],
            "bullets": [
                "Opens the exact pin, not just a street address.",
                "Works with Google Maps, Apple Maps and other installed map apps.",
                "Ideal for invitations, delivery slips, signs and pop-up stalls.",
            ],
            "steps": [
                ("Copy the place link.", "In Google Maps choose Share and copy the link, or read the coordinates from the pin."),
                ("Paste it here.", "Both the long maps URL and a plain latitude, longitude pair work."),
                ("Scan it on site.", "Test the printed code at the real location, where signal and lighting are what guests will have."),
            ],
            "faq": [
                ("Does the code need an internet connection?", "Yes. Maps data is online, so the visitor needs mobile data or WiFi to load the route."),
                ("Can I point at a parking spot or a gate instead of a shop?", "Yes. Use the exact pin for the gate or the parking bay, and say in the label what it marks."),
                ("What if my business moves?", "Make a new code for the new address. A static location code cannot be redirected after printing."),
            ],
        },
        "ar": {
            "title": "باركود QR لموقع Google Maps - وصول مباشر بمسحة واحدة",
            "desc": "أرسل الناس إلى بابك مباشرة بباركود QR يفتح خرائط Google. مجاني وبدون تسجيل ويعمل مع تطبيقات الخرائط، واطبعه على اللافتة أو إشعار التوصيل.",
            "h1": "مولد باركود QR لموقع Google Maps",
            "h2": "أين يفيد باركود الموقع",
            "lede": "تفتح المسحة موقعك الدقيق في تطبيق الخرائط والمسار جاهز. لا عنوان يُكتب خطأً ولا دبوس يسقط في شارع آخر.",
            "paras": [
                "هذا باركود باب المتجر وإشعار التوصيل ودعوة العرس ولوحة المواقف والركن الصعب الوصول إليه في السوق. إحداثيات الخريطة دقيقة، فيصل الزائر إلى مدخلك لا إلى منتصف الشارع.",
                "الصق رابط Google Maps، أو اكتب الإحداثيات كخط عرض وخط طول. يقرأ الباركود تطبيق الخرائط الافتراضي في الهاتف، وهذا مهم حيث لا تكون خرائط Google هي الخيار الأول. وإذا انتقل نشاطك فسيظل الباركود القديم يشير إلى المكان القديم، فأعد الطباعة بدل إعادة الاستخدام.",
            ],
            "bullets": [
                "يفتح الدبوس الدقيق لا مجرد عنوان شارع.",
                "يعمل مع خرائط Google وApple Maps وغيرها من تطبيقات الخرائط.",
                "مناسب للدعوات وإشعارات التوصيل واللوحات والأركان المؤقتة.",
            ],
            "steps": [
                ("انسخ رابط المكان.", "في خرائط Google اختر مشاركة وانسخ الرابط، أو اقرأ الإحداثيات من الدبوس."),
                ("الصقه هنا.", "يعمل رابط الخرائط الطويل وكذلك زوج خط العرض وخط الطول."),
                ("امسحه في الموقع.", "جرّب الباركود المطبوعة في المكان نفسه حيث ستكون إشارة الشبكة والإضاءة كما يراها الضيف."),
            ],
            "faq": [
                ("هل يحتاج الباركود إلى اتصال بالإنترنت؟", "نعم. بيانات الخرائط على الإنترنت، فيحتاج الزائر إلى بيانات أو واي فاي لتحميل المسار."),
                ("هل يمكن أن يشير إلى موقف سيارة أو بوابة بدل المتجر؟", "نعم. استخدم الدبوس الدقيق للبوابة أو الموقف، واكتب في التسمية ما يشير إليه."),
                ("ماذا لو انتقل نشاطي؟", "أنشئ باركودًا جديدًا للعنوان الجديد. باركود الموقع الثابت لا يمكن تحويله بعد الطباعة."),
            ],
        },
    },
    {
        "id": "event",
        "slug": {"en": "event-qr-code-generator", "ar": "event-qr-code"},
        "guide": {"en": "event-invitation-qr-code", "ar": "event-invitation-qr-code"},
        "related": ["location", "menu", "vcard"],
        "en": {
            "title": "Event QR Code Generator - Free Invitation with Calendar",
            "desc": "One scan adds your event to the guest's calendar with date, time, place and notes. Free, no signup, works on iPhone, Android and desktop.",
            "h1": "Event QR Code Generator",
            "h2": "What an event code saves your guests",
            "lede": "Put the whole invitation in a code: title, date, time, place and a note. The scan offers to add it to the calendar, so the details do not get lost in a chat thread.",
            "paras": [
                "Printed invitations, table cards, conference badges and school letters all benefit. The code contains a calendar file rather than a link, which means it works with the calendar app the guest already uses and does not depend on a website staying online.",
                "Include the end time, not just the start: calendar apps need it to draw a proper block and to warn about clashes. Add the address in the location field so the guest can tap through to directions, and keep the note short - dress code, parking or a contact number.",
            ],
            "bullets": [
                "Title, start and end time, place, description and a link.",
                "Opens the phone's own calendar, with a save prompt.",
                "Great for weddings, conferences, classes, open days and clinics.",
            ],
            "steps": [
                ("Fill in the event details.", "Title, date, start and end time, then the venue as it should appear in the calendar."),
                ("Add a short note.", "Dress code, parking, a contact number - anything guests usually have to ask about."),
                ("Test with your own calendar.", "Scan it, save the event, then delete it from your calendar before printing."),
            ],
            "faq": [
                ("Does the guest need an app?", "No. The code opens the calendar app that comes with the phone, or asks which one to use."),
                ("Can I include a link to the venue?", "Yes. Add the map link in the description or use the location field, which many calendar apps make tappable."),
                ("What happens if the event changes?", "Reprint. The calendar entry is created from the code at the moment of the scan, so an old code carries the old details."),
            ],
        },
        "ar": {
            "title": "باركود QR للدعوات والفعاليات - إضافة للتقويم بمسحة",
            "desc": "مسحة واحدة تضيف فعاليتك إلى تقويم الضيف بالتاريخ والوقت والمكان. باركود QR مجاني وبدون تسجيل ويعمل على iPhone وAndroid والحاسب فورًا، وجاهز للطباعة.",
            "h1": "مولد باركود QR للفعاليات",
            "h2": "ماذا يوفر باركود الفعالية على الضيف",
            "lede": "ضع الدعوة كاملة داخل باركود: العنوان والتاريخ والوقت والمكان وملاحظة. تعرض المسحة إضافتها إلى التقويم، فلا تضيع التفاصيل في محادثة.",
            "paras": [
                "تستفيد منه الدعوات المطبوعة وبطاقات الطاولات وشارات المؤتمرات ورسائل المدارس. يحمل الباركود ملف تقويم لا رابطًا، لذا يعمل مع تطبيق التقويم الذي يستخدمه الضيف أصلًا ولا يعتمد على بقاء موقع إلكتروني.",
                "أضف وقت النهاية لا وقت البداية فقط، فالتقويم يحتاجه لرسم المدة وللتنبيه من التعارض. اكتب العنوان في حقل المكان ليستطيع الضيف الانتقال إلى الاتجاهات، وأبقِ الملاحظة قصيرة: الزي أو المواقف أو رقم للتواصل.",
            ],
            "bullets": [
                "العنوان ووقت البداية والنهاية والمكان والوصف ورابط.",
                "يفتح تقويم الهاتف نفسه مع طلب الحفظ.",
                "مناسب للأعراس والمؤتمرات والدورات والأيام المفتوحة والعيادات.",
            ],
            "steps": [
                ("املأ تفاصيل الفعالية.", "العنوان والتاريخ ووقت البداية والنهاية، ثم المكان كما تريد ظهوره في التقويم."),
                ("أضف ملاحظة قصيرة.", "الزي أو المواقف أو رقم تواصل — كل ما يسأل عنه الضيوف عادة."),
                ("جرّبه على تقويمك.", "امسحه واحفظ الفعالية ثم احذفها من تقويمك قبل الطباعة."),
            ],
            "faq": [
                ("هل يحتاج الضيف إلى تطبيق؟", "لا. يفتح الباركود تطبيق التقويم الموجود في الهاتف أو يسأل عن التطبيق المستخدم."),
                ("هل يمكن إضافة رابط المكان؟", "نعم. أضف رابط الخريطة في الوصف أو في حقل المكان الذي يجعل الضغط عليه ممكنًا في كثير من التطبيقات."),
                ("ماذا لو تغيرت الفعالية؟", "أعد الطباعة. تُنشأ الفعالية من الباركود لحظة المسح، فالباركود القديم يحمل التفاصيل القديمة."),
            ],
        },
    },
    {
        "id": "menu",
        "slug": {"en": "menu-qr-code-generator", "ar": "menu-qr-code"},
        "guide": {"en": "restaurant-menu-qr-code", "ar": "restaurant-menu-qr-code"},
        "related": ["wifi", "review", "coupon"],
        "en": {
            "title": "Free Restaurant Menu QR Code Generator (PDF or Link)",
            "desc": "Put your menu on the table as a QR code: link a hosted PDF or type the dishes and prices. Free, no signup, ready for PNG, SVG and print PDF.",
            "h1": "Restaurant Menu QR Code Generator",
            "h2": "Link menu or text menu?",
            "lede": "A free restaurant menu QR code gives guests the menu without passing a laminated card around. Link a hosted PDF or web page, or type the dishes and prices straight into a code that works with no internet.",
            "paras": [
                "A link menu is the flexible choice: update prices in the evening and every code in the room follows, and you can add photos, allergens and translations. The trade-off is that it needs a website and a signal, so keep a few printed menus for the table where reception is poor.",
                "A text menu goes inside the code itself. It works offline, needs no hosting and never breaks, but it cannot be edited and a long list makes a dense code. Either way, print at 3 cm or more on matte stock, place it where guests already look, and test it from a seated position at the table.",
            ],
            "bullets": [
                "Hosted PDF or web menu, or a typed text menu that works offline.",
                "Arabic and English menus, including right-to-left dish names and prices.",
                "One code per table if you want to see which tables scan.",
            ],
            "steps": [
                ("Choose the menu you will keep updated.", "A hosted PDF or page is easiest to change; a typed menu is best for a fixed list."),
                ("Generate the code.", "Paste the link or type the dishes, then check the preview for density."),
                ("Print and test on a table.", "Scan from where a guest sits, and add a short line of instructions under the code."),
            ],
            "faq": [
                ("Is the restaurant menu QR code free?",
                 "Yes. It is free, with no signup and no watermark, and it runs in your browser. A link menu stays editable; a typed menu keeps working offline."),
                ("Do guests need to install anything?", "No. The phone camera opens the menu link, or shows the text menu if you chose that."),
                ("Will the code still work if my site goes down?", "A link menu needs the site to load. A text menu is stored inside the code and keeps working without any server."),
                ("How big should the table code be?", "At least 3 cm square for a table card, larger for a window or a wall, with a quiet white margin and a matte finish."),
            ],
        },
        "ar": {
            "title": "عمل QR كود منيو مطعم مجاني - قائمة الطعام بالباركود",
            "desc": "ضع قائمة مطعمك على الطاولة كباركود QR: اربط ملف PDF أو صفحة، أو اكتب الأطباق والأسعار. مجاني وبدون تسجيل وجاهز للطباعة على كل طاولة.",
            "h1": "مولد باركود QR لقائمة المطعم",
            "h2": "قائمة برابط أم قائمة نصية؟",
            "lede": "امنح الضيوف القائمة دون تمرير بطاقة مغلفة بين الطاولات. اربط ملف PDF أو صفحة، أو اكتب الأطباق والأسعار في باركود يعمل دون إنترنت.",
            "paras": [
                "القائمة بالرابط خيار مرن: عدّل الأسعار مساءً فتتحدث كل باركودات الصالة، ويمكنك إضافة الصور ومسببات الحساسية والترجمة. المقابل أنها تحتاج موقعًا وإشارة شبكة، فاحتفظ بعدد من القوائم المطبوعة للطاولات التي يضعف فيها الاستقبال.",
                "أما القائمة النصية فتعيش داخل الباركود. تعمل دون إنترنت ولا تحتاج استضافة ولا تتعطل، لكنها لا تُعدّل، والقائمة الطويلة تنتج باركودًا كثيفًا. في الحالتين اطبع بعرض 3 سم أو أكثر على ورق مطفي، وضعها حيث ينظر الضيوف، وجرّبها من وضع الجلوس على الطاولة.",
            ],
            "bullets": [
                "قائمة برابط PDF أو صفحة، أو قائمة نصية تعمل دون إنترنت.",
                "قوائم عربية وإنجليزية، بما فيها أسماء الأطباق والأسعار من اليمين إلى اليسار.",
                "باركود لكل طاولة إن أردت معرفة الطاولات التي تمسح أكثر.",
            ],
            "steps": [
                ("اختر القائمة التي ستحدّثها.", "ملف PDF أو صفحة يسهل تغييرهما، والقائمة النصية مناسبة لقائمة ثابتة."),
                ("أنشئ الباركود.", "الصق الرابط أو اكتب الأطباق، ثم راجع كثافة النمط في المعاينة."),
                ("اطبع وجرّب على الطاولة.", "امسحه من مكان جلوس الضيف، وأضف سطر تعليمات قصيرًا تحت الباركود."),
            ],
            "faq": [
                ("هل يحتاج الضيوف تثبيت تطبيق؟", "لا. تفتح كاميرا الهاتف رابط القائمة، أو تعرض القائمة النصية إن اخترت ذلك."),
                ("هل يعمل الباركود إذا توقف موقعي؟", "القائمة بالرابط تحتاج إلى تحميل الموقع. أما القائمة النصية فمحفوظة داخل الباركود وتعمل دون أي خادم."),
                ("ما حجم الباركود المناسب للطاولة؟", "3 سم مربعة على الأقل لبطاقة الطاولة، وأكبر للواجهة أو الحائط، مع هامش أبيض وتشطيب مطفي."),
            ],
        },
    },
    {
        "id": "coupon",
        "slug": {"en": "coupon-qr-code-generator", "ar": "coupon-qr-code"},
        "guide": {"en": "printed-qr-code-size-contrast-quiet-zone", "ar": "printed-qr-code-size-contrast-quiet-zone"},
        "related": ["text", "review", "menu"],
        "en": {
            "title": "Coupon QR Code Generator - Free Discount Code for Print",
            "desc": "Put a discount code, a voucher number or a promo note into a QR code for flyers, receipts and packaging. Free, no signup, PNG, SVG and PDF.",
            "h1": "Coupon QR Code Generator",
            "h2": "Why coupons work better inside a code",
            "lede": "Print the offer in the code, not just the digits. The guest scans, the code shows the voucher number or the terms, and staff reads it without a conversation about which flyer it came from.",
            "paras": [
                "A plain text code carries the voucher number, the percentage or the instruction to show the screen at the till. It works offline, needs no website and cannot be faked by a screenshot that has lost the code, which is what makes it practical for small print runs.",
                "Keep the redeemed and redeemed-off versions different: a single-use number inside the code only stops a second use if your till tracks it. For high-value offers, print the code on the receipt instead of a public flyer, and choose a code size that survives a thumb and a pocket - 2.5 cm is the practical minimum, 3 cm is safer.",
            ],
            "bullets": [
                "Voucher numbers, promo terms and short instructions.",
                "Works offline, so a weak signal at the till is not a problem.",
                "Prints cleanly on receipts, flyers, packaging and table tents.",
            ],
            "steps": [
                ("Write the offer as a short line.", "What the guest gets, any minimum spend, and the date it ends."),
                ("Add the code that staff will key in.", "A voucher number or a word such as SPRING20 is easier at a busy counter."),
                ("Print small and test.", "Aim for 3 cm, use matte paper and scan it after folding it once, the way a customer will."),
            ],
            "faq": [
                ("Can the same code be used twice?", "Yes unless your till records the voucher number. The code itself cannot enforce a single use."),
                ("Should I use a link or plain text?", "Plain text is more reliable at a counter with poor signal. Use a link only if the offer needs a page with terms or a form."),
                ("How small can a coupon code be?", "About 2.5 cm at minimum for a short text code, and 3 cm or more if the code carries a long message or is printed on glossy paper."),
            ],
        },
        "ar": {
            "title": "باركود QR لكوبون الخصم - كود خصم جاهز للطباعة فورًا",
            "desc": "ضع كود الخصم أو رقم القسيمة أو شروط العرض في باركود QR للمنشورات والفواتير والعبوات. مجاني وبدون تسجيل، وباركود واحد لكل عرض تقدمه.",
            "h1": "مولد باركود QR لكوبون الخصم",
            "h2": "لماذا يعمل الكوبون داخل الباركود أفضل",
            "lede": "اطبع العرض داخل الباركود لا الأرقام فقط. يمسح الضيف فيعرض الباركود رقم القسيمة أو الشروط، ويقرأه الموظف دون جدال عن مصدر المنشور.",
            "paras": [
                "باركود النص العادي يحمل رقم القسيمة أو نسبة الخصم أو تعليمات إظهار الشاشة عند الصندوق. يعمل دون إنترنت ولا يحتاج موقعًا ولا يمكن تزييفه بلقطة شاشة فقدت الباركود، وهذا ما يجعله عمليًا للطباعات الصغيرة.",
                "افصل بين النسخة المستخدمة والنسخة السليمة: الرقم أحادي الاستخدام داخل الباركود لا يمنع الاستخدام الثاني إلا إذا كان الصندوق يسجله. وللعروض عالية القيمة اطبع الباركود على الفاتورة لا على منشور عام، واختر حجمًا ينجو من الإبهام والجيب — 2.5 سم الحد العملي و3 سم أكثر أمانًا.",
            ],
            "bullets": [
                "أرقام القسائم وشروط العرض وتعليمات قصيرة.",
                "يعمل دون إنترنت، فضعف الإشارة عند الصندوق ليس مشكلة.",
                "يُطبع بوضوح على الفواتير والمنشورات والعبوات وبطاقات الطاولات.",
            ],
            "steps": [
                ("اكتب العرض في سطر قصير.", "ماذا يحصل الضيف، وأي حد أدنى للشراء، وتاريخ الانتهاء."),
                ("أضف الكود الذي سيُدخله الموظف.", "رقم قسيمة أو كلمة مثل SPRING20 أسهل عند صندوق مزدحم."),
                ("اطبع صغيرًا وجرّب.", "استهدف 3 سم، استخدم ورقًا مطفيًا، وامسحه بعد ثنية واحدة كما سيفعل العميل."),
            ],
            "faq": [
                ("هل يمكن استخدام الباركود مرتين؟", "نعم إلا إذا سجّل الصندوق رقم القسيمة. الباركود نفسه لا يفرض استخدامًا واحدًا."),
                ("أستخدم رابطًا أم نصًا عاديًا؟", "النص العادي أكثر موثوقية عند صندوق ضعيف الإشارة. استخدم الرابط فقط إذا كان العرض يحتاج صفحة شروط أو نموذجًا."),
                ("ما أصغر حجم لباركود الكوبون؟", "نحو 2.5 سم كحد أدنى لباركود نصي قصير، و3 سم أو أكثر إذا حمل رسالة طويلة أو طُبع على ورق لامع."),
            ],
        },
    },
]
