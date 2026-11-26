"""Generator page copy: app download, Bitcoin, PayPal, PDF file."""

GEN = [
    {
        "id": "app",
        "slug": {"en": "app-download-qr-code-generator", "ar": "app-download-qr-code"},
        "guide": {"en": "website-link-qr-code", "ar": "website-link-qr-code"},
        "related": ["url", "video", "social"],
        "en": {
            "title": "App Download QR Code Generator - Free iOS and Android Link",
            "desc": "One scan opens your app in the App Store or on Google Play, with no searching and no wrong app. Free, no signup, PNG, SVG and print PDF.",
            "h1": "App Download QR Code Generator",
            "h2": "Why an install code beats a name",
            "lede": "An app name is easy to say and easy to get wrong. A code takes the phone straight to your listing, so the visitor installs the app you meant instead of a lookalike.",
            "paras": [
                "Put it on packaging, a shop window, a poster, a slide or a receipt. The phone recognises the store link and opens the App Store or Google Play on the right listing, where a single tap installs it.",
                "One store link per code is the honest approach: iOS and Android use different addresses, so either print two codes side by side with clear labels or link to a page that detects the phone and forwards it. A short landing page is usually the cleaner choice for print, because it also gives you a place to explain what the app does.",
            ],
            "bullets": [
                "App Store and Google Play links, or a smart landing page.",
                "Opens the store app directly when it is installed.",
                "Print two labelled codes side by side for a mixed audience.",
            ],
            "steps": [
                ("Copy the store link.", "From App Store Connect or the Play Console, copy the public listing address."),
                ("Decide between one code or two.", "Two labelled codes are clearest in print; one code needs a landing page that forwards by device."),
                ("Test on both phones.", "Scan with an iPhone and an Android and confirm the correct listing opens."),
            ],
            "faq": [
                ("Can one QR code work on both iPhone and Android?", "Not directly. A store link points at one store, so use two codes or a landing page that detects the device."),
                ("Do I need a developer account?", "No. Any public store listing can be linked, including an app you did not build."),
                ("What if the app is not available in a country?", "The store shows its own message. Say the supported countries next to the code to avoid disappointment."),
            ],
        },
        "ar": {
            "title": "باركود QR لتحميل التطبيق - رابط آيفون وأندرويد مباشرة",
            "desc": "مسحة واحدة تفتح تطبيقك في App Store أو Google Play دون بحث. باركود QR مجاني وبدون تسجيل وبلا علامة مائية، بصيغ PNG وSVG وPDF جاهزة للطباعة.",
            "h1": "مولد باركود QR لتحميل التطبيق",
            "h2": "لماذا يتفوق باركود التحميل على الاسم",
            "lede": "اسم التطبيق سهل النطق وسهل الخطأ. يأخذ الباركود الهاتف إلى صفحة تطبيقك مباشرة، فيثبت الزائر التطبيق الذي تقصده لا تطبيقًا مشابهًا.",
            "paras": [
                "ضعه على العبوة أو واجهة المتجر أو الملصق أو العرض التقديمي أو الفاتورة. يتعرف الهاتف على رابط المتجر ويفتح App Store أو Google Play على الصفحة الصحيحة، حيث تكفي لمسة للتثبيت.",
                "الرابط الواحد لكل متجر هو الأسلوب الصادق: عناوين iOS وAndroid مختلفة، لذا اطبع باركودين متجاورين بتسمية واضحة أو اربط صفحة تتعرف على الهاتف وتحوّله. والصفحة الوسيطة القصيرة أنظف للطباعة عادة، لأنها تمنحك أيضًا مساحة لشرح فائدة التطبيق.",
            ],
            "bullets": [
                "روابط App Store وGoogle Play أو صفحة وسيطة ذكية.",
                "يفتح متجر التطبيقات مباشرة إن كان مثبتًا.",
                "اطبع باركودين مسميين جنبًا إلى جنب لجمهور مختلط.",
            ],
            "steps": [
                ("انسخ رابط المتجر.", "من App Store Connect أو Play Console انسخ عنوان الصفحة العامة."),
                ("اختر باركودًا واحدًا أو اثنين.", "باركودان مسميان أوضح في الطباعة، والواحد يحتاج صفحة تحوّل حسب الجهاز."),
                ("جرّب على الهاتفين.", "امسح بـ iPhone وآخر Android وتأكد من فتح الصفحة الصحيحة."),
            ],
            "faq": [
                ("هل يعمل باركود واحد على iPhone وAndroid؟", "ليس مباشرة. رابط المتجر يشير إلى متجر واحد، فاستخدم باركودين أو صفحة تتعرف على الجهاز."),
                ("هل أحتاج حساب مطور؟", "لا. يمكن ربط أي صفحة عامة في المتجر، بما فيها تطبيق لم تبنه أنت."),
                ("ماذا لو لم يكن التطبيق متاحًا في بلد ما؟", "يعرض المتجر رسالته. اكتب البلدان المدعومة بجوار الباركود لتجنب الإحباط."),
            ],
        },
    },
    {
        "id": "bitcoin",
        "slug": {"en": "bitcoin-qr-code-generator", "ar": "bitcoin-qr-code"},
        "guide": {"en": "payment-qr-code", "ar": "payment-qr-code"},
        "related": ["paypal", "url", "text"],
        "en": {
            "title": "Bitcoin QR Code Generator - Free BTC Address and Amount",
            "desc": "Turn a Bitcoin address into a QR code that a wallet can scan, with an optional amount. Free, no signup, nothing stored, PNG, SVG and PDF.",
            "h1": "Bitcoin QR Code Generator",
            "h2": "What a Bitcoin code contains",
            "lede": "A payment QR code fills the wallet with your Bitcoin address and, if you set one, the exact amount. The payer only confirms, so there is no long address to copy and no chance of a wrong character.",
            "paras": [
                "The code follows the standard bitcoin: URI that every wallet understands. Paste the address from your own wallet, add a label or an amount if you want a fixed price, and check the first and last six characters against the screen before printing.",
                "Two safety notes. First, the address is in the code in plain text, so anyone who scans can see your balance history from that address onward; a fresh address per payment is better practice. Second, confirm the network - a legacy address starting with 1, a SegWit address starting with 3 or a bech32 address starting with bc1 are all valid but not interchangeable.",
            ],
            "bullets": [
                "Standard bitcoin: URI that wallets already recognise.",
                "Optional amount in BTC, and an optional label for the payment.",
                "No private key, no seed phrase, nothing sent anywhere.",
            ],
            "steps": [
                ("Copy the address from your wallet.", "Use the receive screen, and generate a fresh address for each new payment if you can."),
                ("Add an amount if it is a fixed price.", "Leave it empty to let the payer choose."),
                ("Verify before printing.", "Compare the first and last six characters, then scan it with your own wallet."),
            ],
            "faq": [
                ("Does the code hold my private key?", "Never. A receiving address is public information; never put a private key or seed phrase into a QR code."),
                ("Is the amount fixed?", "Only if you enter one. Without an amount the payer types it in the wallet, which suits donations and tips."),
                ("Can a wallet read the label?", "Some wallets show it, some ignore it. Treat the label as a note for yourself rather than a message to the payer."),
            ],
        },
        "ar": {
            "title": "باركود QR لبيتكوين - عنوان محفظة BTC جاهز للمسح فورًا",
            "desc": "حوّل عنوان بيتكوين إلى باركود QR تقرأه المحفظة، مع مبلغ اختياري. مجاني وبدون تسجيل ولا يُخزَّن شيء، وأضف المبلغ إن أردت سعرًا ثابتًا.",
            "h1": "مولد باركود QR لبيتكوين",
            "h2": "ماذا يحتوي باركود بيتكوين",
            "lede": "تملأ المسحة المحفظة بعنوانك، ومعها المبلغ المحدد إن وضعته. لا يفعل الدافع سوى التأكيد، فلا عنوان طويل يُنسخ ولا حرف يخطئ.",
            "paras": [
                "يتبع الباركود صيغة bitcoin: القياسية التي تفهمها كل المحافظ. الصق العنوان من محفظتك، وأضف وسمًا أو مبلغًا إن أردت سعرًا ثابتًا، وقارن أول ستة أحرف وآخرها على الشاشة قبل الطباعة.",
                "ملاحظتان أمنيتان. أولًا، العنوان داخل الباركود نص ظاهر، فمن يمسحه يرى سجل معاملات ذلك العنوان لاحقًا، والأفضل عنوان جديد لكل دفعة. ثانيًا، تحقق من الشبكة: العنوان القديم الذي يبدأ بـ1، وعنوان SegWit الذي يبدأ بـ3، وعنوان bech32 الذي يبدأ بـbc1 كلها صحيحة لكنها غير متبادلة.",
            ],
            "bullets": [
                "صيغة bitcoin: القياسية التي تعرفها المحافظ مسبقًا.",
                "مبلغ اختياري بالبيتكوين ووسم اختياري للدفعة.",
                "لا مفتاح خاص ولا عبارة استرداد ولا إرسال لأي جهة.",
            ],
            "steps": [
                ("انسخ العنوان من محفظتك.", "استخدم شاشة الاستلام، وأنشئ عنوانًا جديدًا لكل دفعة إن أمكن."),
                ("أضف المبلغ إن كان السعر ثابتًا.", "اتركه فارغًا ليحدده الدافع."),
                ("تحقق قبل الطباعة.", "قارن أول ستة أحرف وآخرها، ثم امسحه بمحفظتك."),
            ],
            "faq": [
                ("هل يحتوي الباركود مفتاحي الخاص؟", "أبدًا. عنوان الاستلام معلومة عامة، ولا تضع مفتاحًا خاصًا أو عبارة استرداد في باركود."),
                ("هل المبلغ ثابت؟", "فقط إذا كتبته. بدونه يكتبه الدافع في المحفظة، وهو المناسب للتبرعات والإكراميات."),
                ("هل تعرض المحفظة الوسم؟", "بعضها يعرضه وبعضها يتجاهله. اعتبر الوسم ملاحظة لنفسك لا رسالة للدافع."),
            ],
        },
    },
    {
        "id": "paypal",
        "slug": {"en": "paypal-qr-code-generator", "ar": "paypal-qr-code"},
        "guide": {"en": "payment-qr-code", "ar": "payment-qr-code"},
        "related": ["bitcoin", "url", "menu"],
        "en": {
            "title": "PayPal QR Code Generator - Free Payment Link for Print",
            "desc": "Let customers pay you through PayPal with one scan. Free QR codes for a PayPal.me link or invoice page, no signup, PNG, SVG and PDF.",
            "h1": "PayPal QR Code Generator",
            "h2": "Taking payment from a printed page",
            "lede": "A PayPal payment QR code opens your payment page in the customer's browser, signed in or not. It is the simplest way to accept a card or a balance at a market stall, on an invoice or on a poster.",
            "paras": [
                "Paste your PayPal.me address or a payment link you generated in your PayPal account. The scan opens a page where the customer chooses the amount, or pays a fixed one if the link already contains it, and the receipt lands in your PayPal history as usual.",
                "Check what the customer will see before you print: a personal PayPal.me link shows your name, and a business link shows the business name. For a fixed price, generate the link with the amount included and state the total next to the code, so there is no argument at the counter.",
            ],
            "bullets": [
                "PayPal.me links, money request links and invoice pages.",
                "Works in the browser, with the PayPal app opening where installed.",
                "Useful for market stalls, tips, invoices and donations.",
            ],
            "steps": [
                ("Get your payment link.", "Copy the PayPal.me address, or create a money request in PayPal and copy its link."),
                ("Paste it here.", "A shorter link keeps the code clean and easy to print at a small size."),
                ("Scan with a test payment.", "Send yourself a small amount once, then refund it, to confirm the link is yours."),
            ],
            "faq": [
                ("Does the customer need a PayPal account?", "Not always. Depending on your account and country, PayPal also accepts cards without an account."),
                ("Is the money sent instantly?", "The payment is instant, but the balance may take a day or two to become withdrawable, as with any PayPal payment."),
                ("Can I hide the amount?", "Yes. A plain PayPal.me link lets the customer enter the amount; a fixed link is better when the price is known."),
            ],
        },
        "ar": {
            "title": "باركود QR لباي بال - رابط دفع آمن جاهز للطباعة الآن",
            "desc": "اجعل العملاء يدفعون عبر PayPal بمسحة واحدة. باركود مجاني لرابط PayPal.me أو صفحة فاتورة، دون أي تسجيل وبلا علامة مائية على الإطلاق.",
            "h1": "مولد باركود QR لباي بال",
            "h2": "استلام الدفع من ورقة مطبوعة",
            "lede": "يفتح باركود PayPal صفحة الدفع في متصفح العميل، مسجلًا كان أو لا. إنه أبسط طريقة لقبول بطاقة أو رصيد من ركن في سوق أو فاتورة أو ملصق.",
            "paras": [
                "الصق عنوان PayPal.me أو رابط دفع أنشأته في حسابك. تفتح المسحة صفحة يختار فيها العميل المبلغ، أو يدفع مبلغًا ثابتًا إن كان الرابط يحمله، فتصل الإيصالات إلى سجل PayPal كالمعتاد.",
                "تحقق مما سيراه العميل قبل الطباعة: رابط PayPal.me الشخصي يعرض اسمك، ورابط الأعمال يعرض اسم النشاط. وللسعر الثابت أنشئ الرابط بالمبلغ مضمّنًا واكتب الإجمالي بجوار الباركود، فلا جدال عند الصندوق.",
            ],
            "bullets": [
                "روابط PayPal.me وطلبات المال وصفحات الفواتير.",
                "يعمل في المتصفح ويفتح تطبيق PayPal إن كان مثبتًا.",
                "مناسب لأركان الأسواق والإكراميات والفواتير والتبرعات.",
            ],
            "steps": [
                ("احصل على رابط الدفع.", "انسخ عنوان PayPal.me أو أنشئ طلب مال في PayPal وانسخ رابطه."),
                ("الصقه هنا.", "الرابط الأقصر يبقي الباركود أنظف وأسهل في الطباعة الصغيرة."),
                ("جرّب دفعة صغيرة.", "أرسل لنفسك مبلغًا صغيرًا ثم استرجعه للتأكد من أن الرابط لك."),
            ],
            "faq": [
                ("هل يحتاج العميل حساب PayPal؟", "ليس دائمًا. بحسب حسابك وبلدك، يقبل PayPal البطاقات أيضًا دون حساب."),
                ("هل يصل المال فورًا؟", "الدفع فوري، لكن الرصيد قد يحتاج يومًا أو يومين ليصبح قابلًا للسحب، كأي دفعة PayPal."),
                ("هل يمكن إخفاء المبلغ؟", "نعم. رابط PayPal.me العادي يتيح للعميل كتابة المبلغ، والرابط الثابت أفضل عندما يكون السعر معروفًا."),
            ],
        },
    },
    {
        "id": "document",
        "slug": {"en": "pdf-file-qr-code-generator", "ar": "pdf-file-qr-code"},
        "guide": {"en": "pdf-file-qr-code", "ar": "pdf-file-qr-code"},
        "related": ["menu", "url", "text"],
        "en": {
            "title": "PDF QR Code Generator - Free Link to a File or Menu",
            "desc": "Share a PDF, a price list, a form or a manual with one scan. Free QR codes for any public file link, no signup, with PNG, SVG and print PDF.",
            "h1": "PDF and File QR Code Generator",
            "h2": "What the scan can and cannot do",
            "lede": "A file code opens a PDF, a form or any document hosted online. The file is not stored inside the code, so the code only works while the link stays public.",
            "paras": [
                "This is how a one-page menu, a technical sheet, a warranty form or a rental agreement gets from a printed sign into a customer's hands. Paste the public file address, check that it opens in a private window without a login, and print the code next to a line explaining what it contains.",
                "Two limits are worth knowing. A file code is only as durable as its link: move the file, change sharing permissions or let a hosting plan expire and the code is dead. And a PDF on a phone is hard to read if it was designed for A4, so a portrait, single-column version beats a wide print layout every time.",
            ],
            "bullets": [
                "Any public PDF, form, spreadsheet or image link.",
                "Opens in the browser's PDF viewer, then saves to the phone.",
                "Ideal for menus, manuals, forms, price lists and warranties.",
            ],
            "steps": [
                ("Upload the file somewhere public.", "Cloud storage with a public link, or your own website, works best."),
                ("Test the link signed out.", "Open it in a private window: if it asks for a login, customers will be blocked too."),
                ("Print the code with a label.", "Say what the file is, then scan the printed code on both an iPhone and an Android."),
            ],
            "faq": [
                ("Is the PDF inside the QR code?", "No. Only the link is. A PDF is far too large, and a stored file could never be updated."),
                ("What if I need to replace the PDF?", "Upload the new file at the same address, keeping the same file name and folder. Then the printed code still works."),
                ("Does it work without internet?", "No. Opening a hosted file needs a connection, so keep a paper copy for places with poor signal."),
            ],
        },
        "ar": {
            "title": "باركود QR لملفات PDF - رابط ملف أو قائمة طعام للطباعة",
            "desc": "شارك ملف PDF أو قائمة أسعار أو نموذجًا أو دليلًا بمسحة واحدة. باركود مجاني لأي ملف برابط عام، بدون تسجيل، ويُطبع على اللافتة أو الفاتورة.",
            "h1": "مولد باركود QR لملفات PDF",
            "h2": "ما تفعله المسحة وما لا تفعله",
            "lede": "يفتح باركود الملف ملف PDF أو نموذجًا أو أي مستند منشور على الإنترنت. الملف ليس داخل الباركود، لذا يعمل الباركود ما دام الرابط عامًا.",
            "paras": [
                "بهذه الطريقة تنتقل قائمة من صفحة واحدة أو ورقة فنية أو نموذج ضمان أو عقد إيجار من لافتة مطبوعة إلى يد العميل. الصق عنوان الملف العام، وتأكد من فتحه في نافذة خاصة دون تسجيل دخول، واطبع الباركود بجوار سطر يشرح محتواه.",
                "حدّان يستحقان المعرفة. أولًا، عمر باركود الملف كعمر رابطه: انقل الملف أو غيّر صلاحيات المشاركة أو انتهت خطة الاستضافة فيموت الباركود. ثانيًا، قراءة PDF على الهاتف صعبة إن صُمم لمقاس A4، فنسخة طولية بعمود واحد تتفوق دائمًا على تخطيط طباعة عريض.",
            ],
            "bullets": [
                "أي رابط عام لملف PDF أو نموذج أو جدول أو صورة.",
                "يفتح في عارض PDF في المتصفح ثم يُحفظ على الهاتف.",
                "مثالي للقوائم والأدلة والنماذج وقوائم الأسعار والضمانات.",
            ],
            "steps": [
                ("ارفع الملف إلى مكان عام.", "التخزين السحابي برابط عام أو موقعك الخاص هو الأفضل."),
                ("جرّب الرابط دون تسجيل.", "افتحه في نافذة خاصة: إن طلب تسجيل دخول فسيُحجب العملاء أيضًا."),
                ("اطبع الباركود مع تسمية.", "اكتب ما هو الملف، ثم امسح الباركود المطبوع بـ iPhone وآخر Android."),
            ],
            "faq": [
                ("هل ملف PDF داخل الباركود؟", "لا، الرابط فقط. حجم PDF أكبر بكثير، والملف المحفوظ لا يمكن تحديثه أبدًا."),
                ("ماذا لو احتجت استبدال الملف؟", "ارفع الملف الجديد على العنوان نفسه مع الحفاظ على اسم الملف والمجلد، فيبقى الباركود المطبوع يعمل."),
                ("هل يعمل دون إنترنت؟", "لا. فتح ملف مستضاف يحتاج اتصالًا، لذا احتفظ بنسخة ورقية للأماكن ضعيفة الإشارة."),
            ],
        },
    },
]
