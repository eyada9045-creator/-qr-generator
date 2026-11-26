# Guide 5 - a contact card (vCard) QR code for a business card.
GUIDES = [
    {
        "slug": "vcard-qr-code-business-card",
        "gen": "vcard",
        "cat_en": "For work",
        "cat_ar": "للعمل",
        "card_en": "A card that saves itself into the phone's contacts in one tap.",
        "card_ar": "بطاقة تحفظ نفسها في جهات اتصال الهاتف بلمسة واحدة.",
        "cta_en": "Open the contact card generator",
        "cta_ar": "افتح مولّد بطاقات التواصل",
        "read": 8,
        "qr": {
            "text": "BEGIN:VCARD\nVERSION:3.0\nN:Morgan;Alex;;;\nFN:Alex Morgan\nORG:Morgan Studio\nTITLE:Brand designer\nTEL;TYPE=CELL:+971501234567\nEMAIL:alex@example.com\nURL:https://example.com\nNOTE:Open Sunday to Thursday, 9-5\nEND:VCARD",
            "text_ar": "BEGIN:VCARD\nVERSION:3.0\nN:المصمم;ليلى;;;\nFN:ليلى المصمم\nORG:استوديو النور\nTITLE:مصممة هوية بصرية\nTEL;TYPE=CELL:+971501234567\nEMAIL:layla@example.com\nEND:VCARD",
            "alt_en": "A vCard QR code with sample contact details",
            "alt_ar": "رمز QR لبطاقة تواصل ببيانات تجريبية",
            "cap_en": ("<strong>A real vCard code with invented details.</strong> Scan it and the "
                       "phone offers to add <em>Alex Morgan, Morgan Studio</em> to your contacts. "
                       "Every field here is one the generator can fill in for you."),
            "cap_ar": ("<strong>رمز vCard حقيقي ببيانات مُختلقة.</strong> امسحه فيعرض الهاتف إضافة "
                       "<em>ليلى المصمم، استوديو النور</em> إلى جهات اتصالك. وكل حقل هنا يستطيع "
                       "المولّد تعبئته نيابةً عنك."),
        },
        "en": {
            "title": "vCard QR code business card: share a contact in one scan",
            "desc": ("Put your name, phone, email and company into a code that saves itself to the "
                     "phone. Field by field, plus the printing and privacy details that matter."),
            "lede": ("A vCard code carries a small text file instead of a link. When it is scanned, "
                     "the phone reads your name, number, email and company and offers to save them "
                     "as a contact &mdash; no typing, no spelling mistakes, no follow-up email "
                     "asking who just called. Here is how to build one that survives contact with a "
                     "real phone."),
            "body": """
    <h2 id="what-it-holds">What a contact code holds</h2>
    <p>The code contains a vCard: a short block of plain text that starts with <code>BEGIN:VCARD</code> and ends with <code>END:VCARD</code>. Each line is one field, and the phone turns those lines into a contact entry. The version used by most phones is 3.0, which is what the generator writes.</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>Line</th><th>What it becomes</th></tr></thead>
        <tbody>
          <tr><td><code>FN:</code></td><td>Full name, the one shown at the top of the contact.</td></tr>
          <tr><td><code>N:</code></td><td>Name split into family and given parts, used for sorting.</td></tr>
          <tr><td><code>ORG:</code> / <code>TITLE:</code></td><td>Company and job title.</td></tr>
          <tr><td><code>TEL;TYPE=CELL:</code></td><td>Phone number, in international format.</td></tr>
          <tr><td><code>EMAIL:</code></td><td>Email address.</td></tr>
          <tr><td><code>URL:</code></td><td>Website or booking page.</td></tr>
          <tr><td><code>ADR:</code></td><td>Street address, split into the parts the phone expects.</td></tr>
          <tr><td><code>NOTE:</code></td><td>A free line: opening hours, a note about how you met.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="make-it">Make the code in five steps</h2>
    <ol>
      <li>Open the <a href="/#gen-vcard">contact card generator</a>.</li>
      <li>Fill in only what you would put on the front of a card. Name, company, one phone, one email and a website is a complete vCard; eight fields make the code denser and the contact messier.</li>
      <li>Write the phone number with the country code, for example <code>+971 50 123 4567</code>. A local-only number is useless to a client who scans it from another country.</li>
      <li>Check the line of text the generator shows. Your name appears twice &mdash; once in <code>FN</code> and once split in <code>N</code> &mdash; and a mismatch there saves the contact with the wrong sort name.</li>
      <li>Download the SVG for the printer and keep a PNG for email signatures and slide decks.</li>
    </ol>

    <h2 id="catch">The catch to know before you print</h2>
    <p>A vCard code is static. Your job title, your number and your address are inside the picture, and nothing can change them afterwards. If you are promoted, move office or change number, the cards in circulation keep handing out the old details.</p>
    <p>Two honest ways to handle that. Print the code on the back of the card and keep the front for branding that lasts longer, so a replacement run is cheap. Or put the code on a page you control &mdash; a link code to your contact page &mdash; and let the vCard download from there. The second option can be edited forever, but needs a data connection at the moment of the handshake, which is exactly when a conference wifi fails.</p>

    <h2 id="print">Printing it on a card</h2>
    <ul>
      <li><strong>At least 2.5 cm across</strong>, and 3 cm if the card will be scanned in a dim restaurant. Below that, guests angle their phone and give up.</li>
      <li><strong>Matte card stock.</strong> A spot-UV or glossy laminate over the code is the most common reason a beautiful card will not scan.</li>
      <li><strong>Clear white margin.</strong> Do not let the bleed or a border touch the squares.</li>
      <li><strong>Keep the text too.</strong> Name, phone and email printed normally, so the card still works when a phone does not.</li>
      <li><strong>Say what it does.</strong> "Scan to save my contact" removes the guesswork and doubles the number of people who try.</li>
    </ul>

    <h2 id="scan">What the guest actually sees</h2>
    <p>On an iPhone, the Camera app recognises a vCard and shows a banner such as <em>Add Contact</em>; tapping it opens a filled contact card with a Save button. On Android, recent versions show the contact details and ask which account to save to. Scanner apps sometimes show the raw text instead, which looks alarming but is not an error.</p>
    <p>A photo is not included unless you upload one, and most people should not: a photo multiplies the amount of data, the code becomes dense, and the contact gets a low-resolution logo as its avatar.</p>

    <h2 id="privacy">Privacy and spam</h2>
    <ul>
      <li><strong>Anyone who sees the code can read your number and email</strong> &mdash; with a free scanner app, without scanning properly. Do not put a personal mobile on a public poster if that worries you.</li>
      <li><strong>Use a work number.</strong> A code on 1,000 cards should not hand out the line your family calls.</li>
      <li><strong>Skip your home address.</strong> A city and country is enough for a card; a full street address in a code is a gift to anyone who photographs it.</li>
      <li><strong>Expect some spam.</strong> A business email in a printed code will eventually be collected. A separate address for printed material keeps your inbox usable.</li>
    </ul>

    <h2 id="mistakes">Mistakes worth avoiding</h2>
    <ul>
      <li><strong>Commas and semicolons in the wrong place.</strong> In a vCard, <code>N:</code> separates family and given names with a semicolon. Put them in the wrong order and the contact saves as "Morgan Alex" reversed.</li>
      <li><strong>Arabic names in the wrong field.</strong> Put the Arabic spelling in <code>FN</code> as well, so the phone shows it in Arabic rather than only in Latin letters.</li>
      <li><strong>Too many fields.</strong> Three phone numbers, two emails and a fax number produce a dense code and a contact nobody tidies up.</li>
      <li><strong>Testing on one phone.</strong> iPhones and Android phones treat the same vCard slightly differently; check both before a print run.</li>
      <li><strong>A code smaller than your logo.</strong> If the design makes the code decorative, it will not be scanned.</li>
    </ul>
""",
            "faq": [
                ("What is a vCard QR code business card?",
                 "It is a code that carries your details in vCard format, so a scan offers to save your name, phone, email and company straight into the phone's address book - no typing, no app and no watermark."),
                ("Can the code include my photo or logo?",
                 "It can, but it should not. An image multiplies the data, makes the code dense and tiny, and adds little: the contact still needs your name in text."),
                ("Does the scan work offline?",
                 "Yes. A vCard is read from the picture itself, so it works in a basement or on a plane. That is one real advantage over a link to your contact page."),
                ("Can I update the details after printing?",
                 "No. A static code cannot be edited, so a new number means a new print run. Keep the design file, and print on a stock you can reorder cheaply."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR لبطاقة تواصل vCard",
            "desc": "ضع اسمك وهاتفك وبريدك وشركتك في رمز يحفظ نفسه في دفتر هاتف من يمسحه. حقلًا بحقل، مع تفاصيل الطباعة والخصوصية المهمة وأين تحفظها قبل النشر.",
            "lede": ("يحمل رمز vCard ملفًا نصيًا صغيرًا بدل رابط. وعند مسحه يقرأ الهاتف اسمك ورقمك "
                     "وبريدك وشركتك ويعرض حفظها كجهة اتصال &mdash; بلا كتابة ولا أخطاء إملائية ولا "
                     "بريد لاحق يسأل من اتصل. إليك طريقة بناء رمز يصمد أمام هاتف حقيقي."),
            "body": """
    <h2 id="what-it-holds">ما الذي تحمله بطاقة التواصل</h2>
    <p>يحتوي الرمز على vCard: كتلة نص عادي قصيرة تبدأ بـ<code>BEGIN:VCARD</code> وتنتهي بـ<code>END:VCARD</code>. كل سطر حقل واحد، ويحوّل الهاتف تلك السطور إلى جهة اتصال. والإصدار الذي تستخدمه معظم الهواتف هو 3.0، وهو ما يكتبه المولّد.</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>السطر</th><th>إلى ماذا يتحول</th></tr></thead>
        <tbody>
          <tr><td><code>FN:</code></td><td>الاسم الكامل، وهو ما يظهر أعلى جهة الاتصال.</td></tr>
          <tr><td><code>N:</code></td><td>الاسم مقسّمًا إلى عائلة واسم شخصي، ويُستخدم للترتيب.</td></tr>
          <tr><td><code>ORG:</code> / <code>TITLE:</code></td><td>الشركة والمسمى الوظيفي.</td></tr>
          <tr><td><code>TEL;TYPE=CELL:</code></td><td>رقم الهاتف بالصيغة الدولية.</td></tr>
          <tr><td><code>EMAIL:</code></td><td>البريد الإلكتروني.</td></tr>
          <tr><td><code>URL:</code></td><td>الموقع أو صفحة الحجز.</td></tr>
          <tr><td><code>ADR:</code></td><td>العنوان، مقسّمًا إلى الأجزاء التي يتوقعها الهاتف.</td></tr>
          <tr><td><code>NOTE:</code></td><td>سطر حر: ساعات العمل أو ملاحظة عن لقائكما.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="make-it">أنشئ الرمز في خمس خطوات</h2>
    <ol>
      <li>افتح <a href="/?lang=ar#gen-vcard">مولّد بطاقات التواصل</a>.</li>
      <li>املأ ما تضعه على وجه بطاقتك فقط. الاسم والشركة وهاتف واحد وبريد وموقع = بطاقة كاملة؛ أما ثمانية حقول فتجعل الرمز أكثف وجهة الاتصال أكثر فوضى.</li>
      <li>اكتب رقم الهاتف مع رمز الدولة، مثل <code>+971 50 123 4567</code>. فالرقم المحلي فقط لا يفيد عميلًا يمسحه من بلد آخر.</li>
      <li>راجع سطر النص الذي يعرضه المولّد. يظهر اسمك مرتين &mdash; في <code>FN</code> وفي <code>N</code> مقسّمًا &mdash; واختلافهما يحفظ جهة الاتصال باسم ترتيب خاطئ.</li>
      <li>نزّل SVG للمطبعة واحتفظ بـPNG لتوقيع البريد والعروض.</li>
    </ol>

    <h2 id="catch">التحذير الذي يجب معرفته قبل الطباعة</h2>
    <p>رمز vCard ثابت. مسمّاك الوظيفي ورقمك وعنوانك داخل الصورة، ولا شيء يغيّرها بعدها. فإن رُقّيت أو انتقل مكتبك أو تغيّر رقمك، بقيت البطاقات المتداولة تسلّم البيانات القديمة.</p>
    <p>وللتعامل مع ذلك طريقان صادقان. اطبع الرمز على ظهر البطاقة واترك الوجه لهوية تدوم أطول، فتكون إعادة الطباعة رخيصة. أو ضع الرمز على صفحة تملكها &mdash; رمز رابط إلى صفحة تواصلك &mdash; ونزّل منها ملف vCard. والخيار الثاني قابل للتعديل إلى الأبد، لكنه يحتاج اتصال بيانات لحظة المصافحة، وهي بالضبط اللحظة التي تفشل فيها شبكة مؤتمر.</p>

    <h2 id="print">طباعته على البطاقة</h2>
    <ul>
      <li><strong>2.5 سم على الأقل</strong>، و3 سم إن كانت البطاقة ستُمسح في مطعم خفيف الإضاءة. وما دون ذلك يميل الضيف بهاتفه ثم يستسلم.</li>
      <li><strong>ورق مطفي.</strong> التغليف اللامع أو الورنيش الموضعي فوق الرمز هو السبب الأكثر شيوعًا لبطاقة جميلة لا تُمسح.</li>
      <li><strong>هامش أبيض واضح.</strong> لا تدع القص أو الإطار يلمس المربعات.</li>
      <li><strong>أبقِ النص أيضًا.</strong> الاسم والهاتف والبريد مطبوعة عاديًا، فتعمل البطاقة حين لا يعمل هاتف.</li>
      <li><strong>اكتب وظيفته.</strong> «امسح لحفظ بطاقتي» يزيل التردد ويضاعف عدد من يجرب.</li>
    </ul>

    <h2 id="scan">ما يراه الضيف فعلًا</h2>
    <p>على آيفون يتعرف تطبيق الكاميرا على vCard ويعرض شريطًا مثل <em>إضافة جهة اتصال</em>، والضغط عليه يفتح بطاقة مملوءة بزر حفظ. وعلى أندرويد الحديث يعرض تفاصيل الاتصال ويسأل عن الحساب الذي يُحفظ فيه. أما تطبيقات المسح فتعرض أحيانًا النص الخام، وهو يبدو مقلقًا وليس خطأً.</p>
    <p>ولا تُضمَّن صورة إلا إن رفعتها، ومعظم الناس لا يجب أن يفعلوا: فالصورة تضاعف كمية البيانات، ويصبح الرمز كثيفًا، وتحصل جهة الاتصال على شعار منخفض الدقة كصورة رمزية.</p>

    <h2 id="privacy">الخصوصية والإزعاج</h2>
    <ul>
      <li><strong>كل من يرى الرمز يستطيع قراءة رقمك وبريدك</strong> &mdash; بتطبيق مسح مجاني ودون مسح صحيح. فلا تضع جوالًا شخصيًا على ملصق عام إن كان ذلك يقلقك.</li>
      <li><strong>استخدم رقم عمل.</strong> فالرمز على ألف بطاقة لا يجب أن يمنح الخط الذي يتصل به أهلك.</li>
      <li><strong>لا تضع عنوان منزلك.</strong> تكفي المدينة والدولة على بطاقة؛ أما العنوان الكامل داخل رمز فهو هدية لمن يصوّره.</li>
      <li><strong>توقع بعض الإزعاج.</strong> بريد العمل في رمز مطبوع سيُجمع في النهاية. وعنوان منفصل للمطبوعات يحفظ صندوقك صالحًا للاستخدام.</li>
    </ul>

    <h2 id="mistakes">أخطاء تجنّبها</h2>
    <ul>
      <li><strong>فاصلة أو فاصلة منقوطة في غير موضعها.</strong> في vCard يفصل <code>N:</code> بين العائلة والاسم بفاصلة منقوطة. وقلب الترتيب يحفظ جهة الاتصال معكوسة.</li>
      <li><strong>أسماء عربية في حقل خاطئ.</strong> ضع الكتابة العربية في <code>FN</code> أيضًا، ليعرضها الهاتف بالعربية لا بالحروف اللاتينية وحدها.</li>
      <li><strong>حقول كثيرة جدًا.</strong> ثلاثة أرقام وبريدان ورقم فاكس تنتج رمزًا كثيفًا وجهة اتصال لا يرتبها أحد.</li>
      <li><strong>الاختبار على هاتف واحد.</strong> تعالج هواتف آيفون وأندرويد ملف vCard نفسه بشكل مختلف قليلًا؛ جرّب الاثنين قبل الطبعة.</li>
      <li><strong>رمز أصغر من شعارك.</strong> إن جعله التصميم زخرفة فلن يُمسح.</li>
    </ul>
""",
            "faq": [
                ("هل يستطيع الرمز أن يحمل صورتي أو شعار شركتي؟",
                 "يستطيع، لكنه لا ينبغي. فالصورة تضاعف البيانات وتجعل الرمز كثيفًا صغيرًا، ولا تضيف كثيرًا: فجهة الاتصال تحتاج اسمك نصًا على أي حال."),
                ("هل يعمل المسح دون إنترنت؟",
                 "نعم. يُقرأ ملف vCard من الصورة نفسها، فيعمل في قبو أو على متن طائرة. وهذه ميزة حقيقية على رابط إلى صفحة تواصلك."),
                ("هل أستطيع تعديل البيانات بعد الطباعة؟",
                 "لا. الرمز الثابت لا يُعدَّل، فرقم جديد يعني طبعة جديدة. احتفظ بملف التصميم، واطبع على ورق يمكنك إعادة طلبه بسعر رخيص."),
            ],
        },
    },
]
