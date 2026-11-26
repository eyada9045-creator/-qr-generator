"""Generator page copy: URL, text, email, phone."""

GEN = [
    {
        "id": "url",
        "slug": {"en": "url-qr-code-generator", "ar": "url-qr-code"},
        "guide": {"en": "website-link-qr-code", "ar": "website-link-qr-code"},
        "related": ["text", "wifi", "menu"],
        "en": {
            "title": "URL QR Code Generator - Free Link QR Code, No Signup",
            "desc": "Turn any web address into a scannable QR code. Free, no signup and no watermark, and it never expires. Download PNG, SVG or a print-ready PDF.",
            "h1": "URL QR Code Generator",
            "h2": "What a link code is good for",
            "lede": "Type a web address and get a QR code that opens it in one scan. The code is free, carries no watermark, and keeps working because the address is stored inside the code itself.",
            "paras": [
                "Use it wherever a printed or on-screen link beats typing: a shop window, a poster, a slide, a product box or the back of a business card. A long address becomes one small square, so nobody has to spell out a URL again.",
                "The address is encoded exactly as you type it, with https:// added automatically when you leave it out. Nothing is shortened or sent through us, so the code works for as long as the page it points to does. If the destination changes later you need a new code, because a static code always opens the address it was made with.",
            ],
            "bullets": [
                "Paste a full link or a bare domain; https:// is added for you.",
                "Handles Arabic and English paths, including pages with ?query= strings.",
                "Free PNG, SVG and print-ready PDF downloads; everything runs in your browser with no account.",
            ],
            "steps": [
                ("Paste the link.", "Put the full address in the box, including any folder or tracking parameters you need."),
                ("Check the preview.", "The code redraws as you type and a soft hint appears if the address looks incomplete, but it never blocks you."),
                ("Download and test it.", "Save a PNG or SVG, then scan it with a phone camera before you print or share it."),
            ],
            "faq": [
                ("Does the QR code expire?", "No. A static link code carries the address inside it, so it works as long as the page exists. There is no account, subscription or server of ours in the middle."),
                ("Can I change the link after printing?", "Not in the same code. A printed static code always opens the address it was made with, so a changeable destination needs a redirect link that you control."),
                ("Will a very long URL still scan?", "Yes, up to roughly 2,000 characters. Shorter links scan faster and print cleaner, so a bare domain is usually better than a long tracking URL."),
            ],
        },
        "ar": {
            "title": "مولد باركود QR للروابط - كود QR مجاني لأي موقع الآن",
            "desc": "حوّل أي رابط موقع إلى باركود QR يعمل بمسح واحد. مجاني وبدون تسجيل وبدون علامة مائية ولا ينتهي. نزّل PNG أو SVG أو PDF جاهزًا للطباعة.",
            "h1": "مولد باركود QR للروابط",
            "h2": "أين يفيد باركود الرابط",
            "lede": "اكتب عنوان موقع واحصل على باركود QR يفتحه بمسح واحد. الكود مجاني وبدون علامة مائية ويبقى يعمل لأن الرابط محفوظ داخل الكود نفسه.",
            "paras": [
                "استخدمه في كل مكان يكون فيه مسح الكود أسهل من كتابة الرابط: واجهة متجر أو ملصق أو عرض تقديمي أو علبة منتج أو ظهر بطاقة العمل. يتحول الرابط الطويل إلى مربع صغير لا يحتاج أحد إلى كتابته حرفًا بحرف.",
                "يُرمّز الرابط كما كتبته تمامًا، ويضاف https:// تلقائيًا إن لم تكتبه. لا نختصر الروابط ولا نمررها عبر خوادمنا، لذلك يبقى الكود صالحًا ما دامت الصفحة موجودة. وإذا تغيّر العنوان لاحقًا فستحتاج كودًا جديدًا، لأن الكود الثابت يفتح العنوان الذي أُنشئ به دائمًا.",
            ],
            "bullets": [
                "الصق رابطًا كاملًا أو اسم نطاق فقط، وسنضيف https:// تلقائيًا.",
                "يتعامل مع المسارات العربية والإنجليزية، بما فيها الروابط التي تحمل ?query=.",
                "تنزيل مجاني بصيغ PNG وSVG وPDF جاهز للطباعة، وبدون حساب.",
            ],
            "steps": [
                ("الصق الرابط.", "ضع العنوان الكامل في الحقل، مع أي مجلد أو معاملات تتبع تحتاجها."),
                ("راجع المعاينة.", "يتحدث الكود أثناء الكتابة، ويظهر تنبيه لطيف إذا بدا العنوان غير مكتمل، لكنه لا يمنعك أبدًا."),
                ("نزّل الكود وجرّبه.", "احفظ PNG أو SVG ثم امسحه بكاميرا الهاتف قبل الطباعة أو المشاركة."),
            ],
            "faq": [
                ("هل ينتهي باركود الرابط؟", "لا. الكود الثابت يحمل الرابط داخله، لذا يعمل ما دامت الصفحة موجودة، بدون حساب أو اشتراك أو خادم تابع لنا."),
                ("هل يمكن تغيير الرابط بعد الطباعة؟", "ليس في الكود نفسه. الكود المطبوع يفتح العنوان الذي أُنشئ به، لذا يحتاج العنوان القابل للتغيير إلى رابط إعادة توجيه تديره أنت."),
                ("هل يعمل الكود مع رابط طويل جدًا؟", "نعم حتى نحو 2000 حرف. الروابط الأقصر تُمسح أسرع وتُطبع أوضح، لذا غالبًا يكون النطاق المختصر أفضل من رابط تتبع طويل."),
            ],
        },
    },
    {
        "id": "text",
        "slug": {"en": "text-qr-code-generator", "ar": "text-qr-code"},
        "guide": {"en": "static-vs-dynamic-qr-codes", "ar": "static-vs-dynamic-qr-codes"},
        "related": ["url", "email", "coupon"],
        "en": {
            "title": "Text QR Code Generator - Free Plain Text to QR Code",
            "desc": "Put a note, a coupon code or a serial number into a QR code. Free, private and offline: the text stays inside the code and never touches a server.",
            "h1": "Text QR Code Generator",
            "h2": "When plain text is the right code",
            "lede": "Not every scan needs a website. This generator turns a note, a code or a short instruction into a QR code that shows the text on the phone screen instantly.",
            "paras": [
                "Plain text codes are the simplest kind: the phone reads the characters and displays them, with no browser, no login and no network. That makes them reliable in places where a link would fail, such as a warehouse shelf, an equipment label or an event wristband.",
                "Keep the text short. Around 300 characters stays comfortable on a phone screen and prints sharply at small sizes; longer passages still work but force a denser code that needs a bigger print and better light. Arabic and English are both fine, and each language displays in its own direction.",
            ],
            "bullets": [
                "Notes, passwords for a guest network, coupon codes and serial numbers.",
                "Arabic text QR codes keep right-to-left order, and English or a mix works too.",
                "Nothing is uploaded: the text exists only in your browser and inside the code.",
            ],
            "steps": [
                ("Type your text.", "A note, a code or a short set of instructions. Line breaks are kept."),
                ("Watch the density.", "The preview shows the finished pattern; if it looks crowded, shorten the text."),
                ("Download and check.", "Save a PNG for screens or a PDF for a label, then test the exact printed size."),
            ],
            "faq": [
                ("How much text fits in one QR code?", "Up to about 2,000 characters at the lowest error correction, but readability drops as you add text. For printed labels, stay under 300 characters."),
                ("Can people edit the text after it is printed?", "No. A static text code is a picture of that exact text. To change it later you must make a new code and replace the print."),
                ("Is a text code private?", "Yes, as private as the paper it is printed on. Anyone who can see and scan the code can read the text, so do not use it for secrets."),
            ],
        },
        "ar": {
            "title": "مولد باركود QR للنصوص - حوّل أي نص إلى QR كود في ثانية",
            "desc": "ضع ملاحظة أو كود خصم أو رقمًا تسلسليًا داخل باركود QR. مجاني وخاص ويعمل دون إنترنت، فالنص يبقى داخل الكود ولا يُرفع إلى أي خادم أبدًا.",
            "h1": "مولد باركود QR للنصوص",
            "h2": "متى يكون النص هو الخيار الأفضل",
            "lede": "ليس كل مسح يحتاج إلى موقع. يحوّل هذا المولد ملاحظة أو كودًا أو تعليمات قصيرة إلى باركود QR يعرض النص على شاشة الهاتف فورًا.",
            "paras": [
                "باركود النص هو أبسط الأنواع: يقرأ الهاتف الحروف ويعرضها دون متصفح أو تسجيل دخول أو اتصال بالشبكة. لذلك يكون موثوقًا في الأماكن التي يفشل فيها الرابط، مثل رف مستودع أو ملصق معدة أو سوار فعالية.",
                "أبقِ النص قصيرًا. نحو 300 حرف يبقى مريحًا على الشاشة ويُطبع بوضوح بأحجام صغيرة، والنصوص الأطول تعمل أيضًا لكنها تنتج كودًا أكثر كثافة يحتاج طباعة أكبر وإضاءة أفضل. العربية والإنجليزية مدعومتان، وكل لغة تُعرض باتجاهها الصحيح.",
            ],
            "bullets": [
                "ملاحظات، وكلمات مرور لشبكة ضيوف، وأكواد خصم، وأرقام تسلسلية.",
                "العربية أو الإنجليزية أو مزيج منهما في الكود نفسه.",
                "لا شيء يُرفع إلى الإنترنت: النص موجود في متصفحك وداخل الكود فقط.",
            ],
            "steps": [
                ("اكتب النص.", "ملاحظة أو كودًا أو تعليمات قصيرة، وتُحفظ فواصل الأسطر."),
                ("راقب كثافة الكود.", "تعرض المعاينة النمط النهائي، فإن بدا مزدحمًا فاختصر النص."),
                ("نزّل وتحقق.", "احفظ PNG للشاشات أو PDF لملصق، ثم جرّب الحجم المطبوع نفسه."),
            ],
            "faq": [
                ("كم نصًا يتسع في باركود واحد؟", "حتى نحو 2000 حرف بأقل مستوى تصحيح أخطاء، لكن الوضوح يقل مع زيادة النص. للملصقات المطبوعة ابقَ تحت 300 حرف."),
                ("هل يمكن تعديل النص بعد الطباعة؟", "لا. باركود النص الثابت صورة لذلك النص بالذات، ولتغييره تحتاج كودًا جديدًا وطباعة بديلة."),
                ("هل باركود النص خاص؟", "نعم، بخصوصية الورقة المطبوع عليها. من يرى الكود ويمسحه يقرأ النص، فلا تستخدمه للأسرار."),
            ],
        },
    },
    {
        "id": "email",
        "slug": {"en": "email-qr-code-generator", "ar": "email-qr-code"},
        "guide": {"en": "website-link-qr-code", "ar": "website-link-qr-code"},
        "related": ["phone", "vcard", "url"],
        "en": {
            "title": "Email QR Code Generator - Free Prefilled Email Code",
            "desc": "A scan opens a ready email with your address, subject and message filled in. Free, no signup, and the visitor only has to press send.",
            "h1": "Email QR Code Generator",
            "h2": "Where an email code earns its place",
            "lede": "Give people a way to write to you without typing your address. The scan opens their mail app with the recipient, subject and first lines already in place.",
            "paras": [
                "This is useful on packaging, invoices, event stands and shop counters, where a customer might want to ask a question but will not copy an address by hand. A prefilled subject also tells you where the message came from, without any tracking pixels.",
                "The code uses the standard mailto: format that every phone already understands. Keep the message short and friendly: it is a starting point the visitor can rewrite, not a form. If your mail app is not configured on the device, the address is still shown so it can be copied.",
            ],
            "bullets": [
                "Recipient, subject and message body can all be filled in advance.",
                "Works with Gmail, Outlook, Apple Mail and any app that handles mailto: links.",
                "No email is sent by the code itself - the visitor stays in control.",
            ],
            "steps": [
                ("Add the address.", "Use the inbox you actually read, and double-check the spelling."),
                ("Write a short subject.", "Something like Table booking or Product question tells you what the message is about."),
                ("Download and scan.", "Test the code on a phone, then put it where people already stop to read."),
            ],
            "faq": [
                ("Does the code send an email by itself?", "No. It only opens a draft in the visitor's mail app. Nothing leaves the phone until they press send."),
                ("Can the message be in Arabic?", "Yes. The subject and body are UTF-8 encoded, so Arabic arrives correctly in the mail app."),
                ("Will it work if the phone has no mail app?", "The code still opens, but a phone with no configured account may show the address as text to copy. That is normal for mailto: links."),
            ],
        },
        "ar": {
            "title": "باركود QR للبريد الإلكتروني - رسالة جاهزة بمسحة واحدة",
            "desc": "مسحة واحدة تفتح بريدًا جاهزًا بعنوانك وموضوعك ونص رسالتك. باركود QR مجاني وبدون تسجيل، ولا يبقى على الزائر سوى الضغط على إرسال. نزّل PNG أو SVG أو PDF.",
            "h1": "مولد باركود QR للبريد الإلكتروني",
            "h2": "أين يفيد باركود البريد",
            "lede": "امنح الناس طريقة لمراسلتك دون كتابة عنوانك. تفتح المسحة تطبيق البريد والمستلم والموضوع وأول سطور الرسالة جاهزة.",
            "paras": [
                "يفيد ذلك على العبوات والفواتير وأجنحة المعارض وطاولات المتاجر، حيث يريد العميل السؤال لكنه لن ينسخ عنوانًا بيده. كما يكشف الموضوع المكتوب مسبقًا مصدر الرسالة دون أي أدوات تتبع.",
                "يستخدم الكود صيغة mailto: القياسية التي تفهمها كل الهواتف. اجعل الرسالة قصيرة وودية، فهي نقطة بداية يستطيع الزائر تعديلها وليست استمارة. وإن لم يكن البريد مضبوطًا على الجهاز فسيظهر العنوان كنص يمكن نسخه.",
            ],
            "bullets": [
                "يمكن تعبئة المستلم والموضوع ونص الرسالة مسبقًا.",
                "يعمل مع Gmail وOutlook وApple Mail وأي تطبيق يدعم روابط mailto:.",
                "الكود لا يرسل أي بريد بنفسه، فالتحكم يبقى بيد الزائر.",
            ],
            "steps": [
                ("أضف العنوان.", "استخدم البريد الذي تقرأه فعلًا، وتحقق من كتابته."),
                ("اكتب موضوعًا قصيرًا.", "مثل «حجز طاولة» أو «سؤال عن منتج» ليخبرك الموضوع بمحتوى الرسالة."),
                ("نزّل وامسح.", "جرّب الكود على هاتف، ثم ضعه في مكان يتوقف فيه الناس للقراءة."),
            ],
            "faq": [
                ("هل يرسل الكود بريدًا تلقائيًا؟", "لا. يفتح مسودة في تطبيق بريد الزائر فقط، ولا يغادر شيء الهاتف حتى يضغط إرسال."),
                ("هل يمكن أن تكون الرسالة بالعربية؟", "نعم. يُرمّز الموضوع والنص بترميز UTF-8، فتصل العربية سليمة إلى تطبيق البريد."),
                ("ماذا لو لم يكن في الهاتف تطبيق بريد؟", "يفتح الكود لكن قد يعرض الهاتف العنوان نصًا للنسخ. هذا سلوك طبيعي لروابط mailto:."),
            ],
        },
    },
    {
        "id": "phone",
        "slug": {"en": "phone-qr-code-generator", "ar": "phone-qr-code"},
        "guide": {"en": "vcard-qr-code-business-card", "ar": "vcard-qr-code-business-card"},
        "related": ["vcard", "whatsapp", "sms"],
        "en": {
            "title": "Phone QR Code Generator - Free One-Tap Calling Code",
            "desc": "One scan dials your number, with no digits to copy. Free phone QR codes for posters, vans, receipts and shop windows. PNG, SVG and PDF.",
            "h1": "Phone QR Code Generator",
            "h2": "Why a calling code beats a printed number",
            "lede": "A phone code opens the dialler with your number already typed in. The caller checks it and presses call, so a mistyped digit never sends them to a stranger.",
            "paras": [
                "Printed digits get misread, especially at a distance or in bad light. A code removes that failure: vans, shop shutters, delivery notes and service stickers can all carry one, and anyone with a phone can reach you in two taps.",
                "Always include the country code. A number stored with +971, +44 or +20 works when the phone is abroad and on a phone with a foreign SIM, which is exactly when a customer is most likely to need it. Spaces and dashes are stripped automatically, so write the number the way you would say it.",
            ],
            "bullets": [
                "Opens the dialler with the number filled in, ready to call.",
                "Country code is kept, so the code works from anywhere.",
                "Ideal for vehicles, storefronts, invoices and equipment labels.",
            ],
            "steps": [
                ("Enter the number.", "Start with the country code, for example +971 50 123 4567."),
                ("Pick a size.", "400 px suits a receipt, 1000 px suits a van or a window sticker."),
                ("Download and test.", "Scan it once yourself and confirm the dialler shows every digit correctly."),
            ],
            "faq": [
                ("Does scanning call the number automatically?", "No. The phone shows the number and asks before dialling, which prevents accidental calls and lets the caller check it."),
                ("Should I include the country code?", "Yes. With the country code the code works for visitors and for phones roaming abroad. Without it, a foreign SIM may fail."),
                ("Can the code open WhatsApp instead?", "Not this one. Use the WhatsApp generator for a chat link; keep a phone code for ordinary calls."),
            ],
        },
        "ar": {
            "title": "باركود QR للهاتف - اتصال بلمسة واحدة مجانًا تمامًا",
            "desc": "مسحة واحدة تفتح لوحة الاتصال برقمك جاهزًا دون نسخ أرقام. باركود مجاني للملصقات والسيارات والفواتير وواجهات المتاجر، بصيغ PNG وSVG وPDF.",
            "h1": "مولد باركود QR للهاتف",
            "h2": "لماذا يتفوق باركود الاتصال على الرقم المطبوع",
            "lede": "يفتح باركود الهاتف لوحة الاتصال والرقم مكتوب مسبقًا. يراجعه المتصل ثم يضغط اتصال، فلا يخطئ رقم فيصل إلى شخص آخر.",
            "paras": [
                "الأرقام المطبوعة تُقرأ خطأً، خصوصًا من بعيد أو في إضاءة ضعيفة. يزيل الكود هذا الخلل: السيارات وأبواب المتاجر وإشعارات التسليم وملصقات الصيانة كلها تحمله، ويصل إليك أي شخص في لمستين.",
                "أضف رمز الدولة دائمًا. الرقم المكتوب بصيغة ‎+971‎ أو ‎+44‎ أو ‎+20‎ يعمل خارج البلد ومع شريحة أجنبية، وهي الحالة التي يحتاج فيها العميل إليك أكثر. وتُحذف المسافات والشرطات تلقائيًا، فاكتب الرقم كما تنطقه.",
            ],
            "bullets": [
                "يفتح لوحة الاتصال والرقم معبأ وجاهز للاتصال.",
                "يحتفظ برمز الدولة ليعمل الكود من أي مكان.",
                "مناسب للمركبات وواجهات المتاجر والفواتير وملصقات المعدات.",
            ],
            "steps": [
                ("أدخل الرقم.", "ابدأ برمز الدولة، مثل ‎+971 50 123 4567‎."),
                ("اختر الحجم.", "400 بكسل يكفي للفاتورة، و1000 بكسل لملصق سيارة أو واجهة."),
                ("نزّل وجرّب.", "امسحه بنفسك مرة وتأكد من ظهور كل رقم في لوحة الاتصال."),
            ],
            "faq": [
                ("هل يتصل الكود بالرقم تلقائيًا؟", "لا. يعرض الهاتف الرقم ويسأل قبل الاتصال، ما يمنع الاتصال بالخطأ ويتيح للمتصل مراجعته."),
                ("هل أضيف رمز الدولة؟", "نعم. فرمز الدولة يجعل الكود يعمل للزوار وللهواتف في التجوال، وبدونه قد تفشل الشريحة الأجنبية."),
                ("هل يمكن أن يفتح الكود واتساب بدلًا من ذلك؟", "ليس هذا الكود. استخدم مولد واتساب لرابط محادثة، وأبقِ كود الهاتف للمكالمات العادية."),
            ],
        },
    },
]
