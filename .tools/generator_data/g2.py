"""Generator page copy: SMS, WhatsApp, WiFi, contact card."""

GEN = [
    {
        "id": "sms",
        "slug": {"en": "sms-qr-code-generator", "ar": "sms-qr-code"},
        "guide": {"en": "whatsapp-qr-code", "ar": "whatsapp-qr-code"},
        "related": ["phone", "whatsapp", "vcard"],
        "en": {
            "title": "SMS QR Code Generator - Free Prefilled Text Message",
            "desc": "A scan opens a text message with your number and wording already filled in. Free, no signup, and works with the Messages app on iPhone and Android.",
            "h1": "SMS QR Code Generator",
            "h2": "When a text-message code makes sense",
            "lede": "Give people a way to text you without typing a number. The scan opens their messages app with the recipient and text ready, so all they do is press send.",
            "paras": [
                "Text messages still reach people who ignore email and never install another app. A code on a poster, a delivery note or a market stall turns I should message them into one action, and the prefilled wording means you get the reply in the shape you need.",
                "Keep the message short: a keyword such as BOOK or a line like I would like a quote works better than a paragraph. The code uses the standard sms: format, which opens the messages app rather than sending anything silently, and the visitor can always edit the text before sending.",
            ],
            "bullets": [
                "Prefilled number and message, editable before sending.",
                "Works with the built-in Messages app on iPhone and Android.",
                "Useful for bookings, quotes, orders and feedback lines.",
            ],
            "steps": [
                ("Enter the number.", "Include the country code so the message reaches you from a foreign SIM."),
                ("Write the first line.", "A keyword or a short request gives the reply a useful shape."),
                ("Download and test.", "Scan the code on a phone and check that the messages app opens with both fields filled."),
            ],
            "faq": [
                ("Does the code send the message automatically?", "No. It opens the messages app with the text ready and waits for the visitor to press send."),
                ("Do I need a short code or a paid SMS service?", "No. The code points at your ordinary mobile number, so replies arrive in your normal inbox."),
                ("Can the prefilled text be in Arabic?", "Yes. The body is URL-encoded as UTF-8, so Arabic appears correctly in the message field."),
            ],
        },
        "ar": {
            "title": "باركود QR للرسائل النصية - رسالة نصية جاهزة بمسحة واحدة",
            "desc": "مسحة واحدة تفتح رسالة نصية برقمك ونصها جاهزًا. باركود QR مجاني وبدون تسجيل ويعمل مع تطبيق الرسائل على iPhone وAndroid، مع تنزيل PNG أو SVG أو PDF.",
            "h1": "مولد باركود QR للرسائل النصية",
            "h2": "متى يفيد باركود الرسائل",
            "lede": "امنح الناس طريقة لمراسلتك دون كتابة رقم. تفتح المسحة تطبيق الرسائل والمستلم والنص جاهزان، ولا يبقى على الزائر سوى الإرسال.",
            "paras": [
                "لا تزال الرسائل النصية تصل إلى من يتجاهل البريد ولا يثبّت تطبيقًا جديدًا. يحوّل الباركود على ملصق أو إشعار تسليم أو ركن في سوق عبارة «سأراسله» إلى خطوة واحدة، والنص المكتوب مسبقًا يجعل الرد بالشكل الذي تحتاجه.",
                "أبقِ الرسالة قصيرة: كلمة مثل «حجز» أو سطر مثل «أود عرض سعر» أفضل من فقرة. يستخدم الكود صيغة sms: القياسية التي تفتح تطبيق الرسائل ولا ترسل شيئًا في الخفاء، ويستطيع الزائر تعديل النص دائمًا قبل الإرسال.",
            ],
            "bullets": [
                "رقم ونص معبآن مسبقًا وقابلان للتعديل قبل الإرسال.",
                "يعمل مع تطبيق الرسائل المدمج في iPhone وAndroid.",
                "مناسب للحجوزات وعروض الأسعار والطلبات وخطوط الملاحظات.",
            ],
            "steps": [
                ("أدخل الرقم.", "أضف رمز الدولة لتصل الرسالة من أي شريحة أجنبية."),
                ("اكتب أول سطر.", "كلمة مفتاحية أو طلب قصير يمنح الرد شكلًا مفيدًا."),
                ("نزّل وجرّب.", "امسح الباركود على هاتف وتأكد من فتح تطبيق الرسائل بالحقلين معبأين."),
            ],
            "faq": [
                ("هل يرسل الباركود الرسالة تلقائيًا؟", "لا. يفتح تطبيق الرسائل والنص جاهز وينتظر ضغط الزائر على إرسال."),
                ("هل أحتاج إلى رقم قصير أو خدمة رسائل مدفوعة؟", "لا. يشير الباركود إلى رقمك العادي، فتصل الردود إلى صندوقك المعتاد."),
                ("هل يمكن أن يكون النص بالعربية؟", "نعم. يُرمّز النص بترميز UTF-8 فتظهر العربية سليمة في حقل الرسالة."),
            ],
        },
    },
    {
        "id": "whatsapp",
        "slug": {"en": "whatsapp-qr-code-generator", "ar": "whatsapp-qr-code"},
        "guide": {"en": "whatsapp-qr-code", "ar": "whatsapp-qr-code"},
        "related": ["phone", "sms", "menu"],
        "en": {
            "title": "WhatsApp QR Code Generator - Free Chat Link with Message",
            "desc": "One scan opens a WhatsApp chat with your number and an optional first message. Free, no signup, no app of ours in the middle, PNG, SVG and PDF.",
            "h1": "WhatsApp QR Code Generator",
            "h2": "Why a WhatsApp chat code works",
            "lede": "This WhatsApp QR code generator turns your number into a code that opens a chat with you, with a first line already written. The customer scans and sends, so a conversation starts in one gesture.",
            "paras": [
                "This is the code for a shop counter, a delivery bag, a property sign or a restaurant table: places where someone is already holding a phone and would rather type nothing. Because it opens the real WhatsApp app, every message lands in the same inbox you already answer.",
                "Write the number in international form with digits only, starting with the country code. Arabic and English both work, and the optional message can ask the question for the customer - I would like to book a table, or Is this item in stock? - which keeps the first reply short.",
            ],
            "bullets": [
                "Opens the WhatsApp chat directly, with no extra app to install.",
                "Optional prefilled message, in Arabic or English.",
                "Works for individuals, shops, support lines and delivery teams.",
            ],
            "steps": [
                ("Enter the number.", "Country code first, digits only, with no plus sign or spaces: 971501234567."),
                ("Add a first message.", "Optional, and worth it: a greeting tells you which poster or table the scan came from."),
                ("Test before printing.", "Scan it with a second phone and check the chat opens on the right number."),
            ],
            "faq": [
                ("Do I need a WhatsApp Business account?", "No, but a business account adds a catalogue, opening hours and quick replies, which pairs well with a printed code."),
                ("Why does the number need no plus sign?", "The wa.me link format expects digits only, starting with the country code. A plus sign can break the link on some phones."),
                ("Can I use the same code on a menu and a flyer?", "Yes. The code only opens a chat; the message text is what tells you where it was scanned."),
            ],
        },
        "ar": {
            "title": "رابط واتساب QR - باركود لبدء محادثة مباشرة مجانًا الآن",
            "desc": "مسحة واحدة تفتح محادثة واتساب برقمك ورسالة أولى اختيارية. باركود QR مجاني وبدون تسجيل، ويعمل في واتساب بزنس أو العادي، بصيغ PNG وSVG وPDF.",
            "h1": "مولد رابط واتساب QR",
            "h2": "لماذا يعمل باركود محادثة واتساب",
            "lede": "حوّل رقم واتساب إلى باركود يفتح محادثة معك ورسالة أولى مكتوبة. يمسح العميل ويرسل، فتبدأ المحادثة بحركة واحدة.",
            "paras": [
                "هذا باركود طاولة المطعم وطاولة المتجر وكيس التوصيل ولوحة العقار: أماكن يكون فيها الشخص ممسكًا بهاتفه ولا يريد كتابة شيء. ولأنه يفتح تطبيق واتساب نفسه، تصل كل الرسائل إلى الصندوق الذي ترد عليه أصلًا.",
                "اكتب الرقم بالصيغة الدولية وبأرقام فقط تبدأ برمز الدولة. العربية والإنجليزية تعملان، ويمكن للرسالة الاختيارية أن تطرح السؤال عن العميل — «أود حجز طاولة» أو «هل هذا المنتج متوفر؟» — فيبقى الرد الأول قصيرًا.",
            ],
            "bullets": [
                "يفتح محادثة واتساب مباشرة دون تطبيق إضافي.",
                "رسالة أولى اختيارية بالعربية أو الإنجليزية.",
                "مناسب للأفراد والمتاجر وخطوط الدعم وفرق التوصيل.",
            ],
            "steps": [
                ("أدخل الرقم.", "رمز الدولة أولًا وأرقام فقط بدون علامة زائد أو مسافات: 971501234567."),
                ("أضف رسالة أولى.", "اختيارية لكنها مفيدة: التحية تخبرك من أي ملصق أو طاولة جاء المسح."),
                ("جرّب قبل الطباعة.", "امسحه بهاتف آخر وتأكد من فتح المحادثة على الرقم الصحيح."),
            ],
            "faq": [
                ("هل أحتاج حساب واتساب أعمال؟", "لا، لكن حساب الأعمال يضيف كتالوجًا وساعات عمل وردودًا سريعة، وهي إضافات تناسب الباركود المطبوع."),
                ("لماذا بدون علامة زائد في الرقم؟", "صيغة رابط wa.me تتوقع أرقامًا فقط تبدأ برمز الدولة، وعلامة الزائد قد تُفسد الرابط على بعض الهواتف."),
                ("هل أستخدم الباركود نفسه على القائمة والمنشور؟", "نعم. الباركود يفتح محادثة فقط، والنص هو ما يخبرك أين تم مسحه."),
            ],
        },
    },
    {
        "id": "wifi",
        "slug": {"en": "wifi-qr-code-generator", "ar": "wifi-qr-code"},
        "guide": {"en": "wifi-qr-code-guests", "ar": "wifi-qr-code-guests"},
        "related": ["menu", "vcard", "url"],
        "en": {
            "title": "WiFi QR Code Generator - Free, Guests Connect in One Scan",
            "desc": "Turn your network name and password into a QR code guests scan to connect. Free, no signup, works on iPhone and Android, with PNG, SVG and PDF.",
            "h1": "WiFi QR Code Generator",
            "h2": "What the WiFi code actually does",
            "lede": "Put your guest network on a card and let visitors join with one scan. The phone reads the network name and password from the code and offers to connect, so nobody spells out a password again.",
            "paras": [
                "The code holds the network name, the password and the security type as plain text in a format phones already understand. Nothing is sent to a server and the router is not touched: the phone simply treats the scan as if the password had been typed in.",
                "Use a guest network rather than the one your till and cameras sit on, and remember that anyone who sees the card can join. The password is not hidden, so treat the printed code like a password on the wall, and change both together if the card ever goes somewhere you did not intend.",
            ],
            "bullets": [
                "Guests join by scanning, with no typing and no questions.",
                "Supports WPA/WPA2/WPA3, WEP, open networks and hidden SSIDs.",
                "Arabic and English network names both encode correctly.",
            ],
            "steps": [
                ("Copy the network name exactly.", "Check capitals, spaces and trailing characters against the router settings page."),
                ("Type the password and pick the security type.", "Choose WPA for modern networks, No password for an open guest network."),
                ("Print at 3 cm or wider, then test.", "Scan the printed card with an iPhone and an Android phone before you put it on the table."),
            ],
            "faq": [
                ("How do I make a WiFi QR code for guests?",
                 "Type the guest network name and password below, choose WPA, then print the code at 3 cm or wider. It is free, with no signup and no watermark, and it runs in your browser, so the password never leaves the device."),
                ("Do guests need an app?", "No. iPhones join from the Camera app and modern Android phones from the camera or the quick settings scanner."),
                ("Is the password visible in the code?", "Yes. A WiFi code stores the password in readable text, so anyone who scans it can join and see it. Use a guest network you can rotate."),
                ("Why does my phone connect but show no internet?", "That is usually the venue's login page or a router limit, not the code. The network accepted the password and then asked for something else."),
            ],
        },
        "ar": {
            "title": "مولد باركود QR للواي فاي - ادخل الشبكة بمسح الكود مباشرة",
            "desc": "حوّل اسم شبكتك وكلمة المرور إلى باركود QR يمسحه الضيوف للاتصال. مجاني وبدون تسجيل ويعمل على iPhone وAndroid دون كتابة كلمة المرور.",
            "h1": "مولد QR للواي فاي",
            "h2": "ماذا يفعل باركود الواي فاي فعلًا",
            "lede": "ضع شبكة الضيوف على بطاقة ليدخل الزائر بمسحة واحدة. يقرأ الهاتف اسم الشبكة وكلمة المرور من الباركود ويعرض الاتصال، فلا يتهجى أحد كلمة المرور مرة أخرى.",
            "paras": [
                "يحمل الباركود اسم الشبكة وكلمة المرور ونوع الحماية كنص عادي بصيغة تفهمها الهواتف. لا يُرسل شيء إلى خادم ولا يُعدّل الراوتر: يتعامل الهاتف مع المسحة كأن كلمة المرور كُتبت يدويًا.",
                "استخدم شبكة ضيوف منفصلة عن شبكة الصندوق والكاميرات، وتذكّر أن من يرى البطاقة يستطيع الدخول. كلمة المرور ليست مخفية، فتعامل مع الباركود المطبوع ككلمة مرور على الحائط، وغيّر الاثنين معًا إن انتقلت البطاقة إلى مكان لم تقصده.",
            ],
            "bullets": [
                "يدخل الضيوف بالمسح دون كتابة أو أسئلة.",
                "يدعم WPA/WPA2/WPA3 وWEP والشبكات المفتوحة والمخفية.",
                "أسماء الشبكات العربية والإنجليزية تُرمّز بشكل صحيح.",
            ],
            "steps": [
                ("انسخ اسم الشبكة بدقة.", "تحقق من الأحرف الكبيرة والمسافات والأحرف الزائدة في إعدادات الراوتر."),
                ("اكتب كلمة المرور واختر نوع الحماية.", "اختر WPA للشبكات الحديثة، وبدون كلمة مرور لشبكة ضيوف مفتوحة."),
                ("اطبع بعرض 3 سم أو أكثر ثم جرّب.", "امسح البطاقة المطبوعة بهاتف iPhone وآخر Android قبل وضعها على الطاولة."),
            ],
            "faq": [
                ("هل يحتاج الضيوف إلى تطبيق؟", "لا. ينضم iPhone من تطبيق الكاميرا، وينضم Android الحديث من الكاميرا أو ماسح الإعدادات السريعة."),
                ("هل كلمة المرور ظاهرة في الباركود؟", "نعم. باركود الواي فاي يخزّن كلمة المرور نصًا مقروءًا، فمن يمسحه يدخل ويراها. استخدم شبكة ضيوف يمكنك تغييرها."),
                ("لماذا يتصل الهاتف ولا يوجد إنترنت؟", "السبب عادة صفحة تسجيل دخول المكان أو حد أجهزة في الراوتر، وليس الباركود. قبلت الشبكة كلمة المرور ثم طلبت شيئًا آخر."),
            ],
        },
    },
    {
        "id": "vcard",
        "slug": {"en": "vcard-qr-code-generator", "ar": "vcard-qr-code"},
        "guide": {"en": "vcard-qr-code-business-card", "ar": "vcard-qr-code-business-card"},
        "related": ["phone", "email", "social"],
        "en": {
            "title": "vCard QR Code Generator - Free Digital Business Card",
            "desc": "Put your name, phone, email and company into one code that saves straight to a phone's contacts. Free vCard QR codes, no signup, PNG, SVG and PDF.",
            "h1": "vCard QR Code Generator",
            "h2": "Why a contact-card code is worth printing",
            "lede": "One scan and your details are in the other person's address book, spelled correctly, with no card to lose. This is the digital half of a business card.",
            "paras": [
                "The code carries a small vCard file, the same format phones use when they share a contact. Name, company, job title, phone, email, website, city and a note all fit, and the phone offers to save them as a new contact rather than showing a block of text.",
                "It belongs on a paper card, an email signature image, a conference badge, a shop window or the back of a van. Keep a short note field for the thing people always ask - opening hours, a booking line, a second language - and check the code on both an iPhone and an Android phone, because each one lays the saved fields out differently.",
            ],
            "bullets": [
                "Name, company, title, phone, email, website, city and a note.",
                "Saves as a real contact, not as text to copy by hand.",
                "Arabic names and titles are stored as UTF-8 and display correctly.",
            ],
            "steps": [
                ("Fill in the fields you want shared.", "Leave anything private empty; every filled field is visible to anyone who scans."),
                ("Check the preview.", "A long note makes the code denser, so trim it if the pattern looks crowded."),
                ("Download and test on two phones.", "Scan with an iPhone and an Android, then confirm the contact saves with the right name."),
            ],
            "faq": [
                ("Is a vCard QR code business card the same as a link code?", "No. A vCard QR code business card carries the details inside the code and works offline; a link code needs a website. The vCard is better for saving a contact."),
                ("Can I update the details later?", "Not in a printed code. Each change needs a new code and a new print run."),
                ("Will it add the contact automatically?", "The phone shows a preview and asks before saving. That is the standard behaviour on both iPhone and Android."),
            ],
        },
        "ar": {
            "title": "مولد باركود بطاقة العمل vCard - حفظ جهة اتصال بمسحة",
            "desc": "ضع اسمك وهاتفك وبريدك وشركتك في باركود QR واحد يُحفظ في جهات اتصال الهاتف. مجاني وبدون تسجيل، بصيغ PNG وSVG وPDF جاهزة للطباعة فورًا.",
            "h1": "مولد باركود بطاقة العمل vCard",
            "h2": "لماذا يستحق باركود جهة الاتصال الطباعة",
            "lede": "مسحة واحدة وتصبح بياناتك في دفتر هاتف الطرف الآخر، مكتوبة بشكل صحيح، دون بطاقة تُفقد. هذا هو النصف الرقمي من بطاقة العمل.",
            "paras": [
                "يحمل الباركود ملف vCard صغيرًا، وهو الصيغة نفسها التي تستخدمها الهواتف عند مشاركة جهة اتصال. يتسع للاسم والشركة والمسمى والهاتف والبريد والموقع والمدينة وملاحظة، ويعرض الهاتف حفظها كجهة اتصال جديدة بدل عرض نص فقط.",
                "مكانه بطاقة ورقية أو صورة في توقيع البريد أو شارة مؤتمر أو واجهة متجر أو ظهر سيارة. أبقِ حقل الملاحظة قصيرًا لما يُسأل عنه دائمًا — ساعات العمل أو خط الحجز أو اللغة الثانية — وجرّب الباركود على iPhone وAndroid لأن كليهما يرتب الحقول المحفوظة بطريقته.",
            ],
            "bullets": [
                "الاسم والشركة والمسمى والهاتف والبريد والموقع والمدينة وملاحظة.",
                "يُحفظ كجهة اتصال حقيقية لا كنص يُنسخ يدويًا.",
                "الأسماء والمسميات العربية تُحفظ بترميز UTF-8 وتظهر صحيحة.",
            ],
            "steps": [
                ("املأ الحقول التي تريد مشاركتها.", "اترك أي حقل خاص فارغًا، فكل حقل مملوء يراه من يمسح الباركود."),
                ("راجع المعاينة.", "الملاحظة الطويلة تجعل الباركود أكثر كثافة، فاختصرها إن بدا النمط مزدحمًا."),
                ("نزّل وجرّب على هاتفين.", "امسح بـ iPhone وآخر Android ثم تأكد من حفظ جهة الاتصال بالاسم الصحيح."),
            ],
            "faq": [
                ("هل باركود vCard مثل رابط بطاقة العمل؟", "لا. باركود vCard يحمل البيانات داخله ويعمل دون إنترنت، أما باركود الرابط فيحتاج موقعًا. vCard أفضل لحفظ جهة اتصال."),
                ("هل يمكن تحديث البيانات لاحقًا؟", "ليس في باركود مطبوع. كل تغيير يحتاج باركود جديدًا وطباعة جديدة."),
                ("هل يضيف جهة الاتصال تلقائيًا؟", "يعرض الهاتف معاينة ويسأل قبل الحفظ، وهذا السلوك المعتاد على iPhone وAndroid."),
            ],
        },
    },
]
