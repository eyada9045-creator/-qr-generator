# Guide 1 - a QR code for a website link.
GUIDES = [
    {
        "slug": "website-link-qr-code",
        "gen": "url",
        "cat_en": "Links",
        "cat_ar": "الروابط",
        "card_en": "Make a code that opens a page, then test it the way a stranger will.",
        "card_ar": "أنشئ رمزًا يفتح صفحة، ثم اختبره كما سيفعل غريب.",
        "cta_en": "Open the link generator",
        "cta_ar": "افتح مولّد الروابط",
        "read": 8,
        "qr": {
            "text": "https://qr-generator-5ti.pages.dev/",
            "text_ar": "https://qr-generator-5ti.pages.dev/?lang=ar",
            "alt_en": "A link QR code that opens this website",
            "alt_ar": "رمز QR لرابط يفتح هذا الموقع",
            "cap_en": ("<strong>Made with this site's link generator.</strong> The address inside is "
                       "this site's own. Scan it with your phone camera: the code opens the page, "
                       "and the same image is what you would send to a printer."),
            "cap_ar": ("<strong>أُنشئ بمولّد الروابط في هذا الموقع.</strong> العنوان داخله هو عنوان "
                       "هذا الموقع. امسحه بكاميرا هاتفك: يفتح الرمز الصفحة، والصورة نفسها هي ما "
                       "ترسله إلى المطبعة."),
        },
        "en": {
            "title": "QR code for a website link (test it first)",
            "desc": ("Make a link QR code in a minute, then test it the way a stranger will: two "
                     "phones, real distance, and a check of the exact address it opens."),
            "lede": ("A link code is the simplest QR code there is: it holds one web address and "
                     "nothing else. That is also why so many printed ones fail. The code is easy to "
                     "make; what people skip is opening it from three metres away before sending the "
                     "file to a printer. This guide makes the code, then checks it properly."),
            "body": """
    <h2 id="what-it-holds">What a link code actually holds</h2>
    <p>A link code contains one thing: the address as plain text, for example <code>https://example.com/menu</code>. There is no account, no database and no redirect. The phone reads the characters, checks that they look like a web address, then offers to open them.</p>
    <p>So the code works as long as the page works, and you cannot edit it afterwards: every character, including a stray capital letter, is frozen into the pattern of squares.</p>

    <h2 id="make-it">Make the code in five steps</h2>
    <ol>
      <li>Open the <a href="/#gen-url">link generator</a>. It already contains this site's own address, so you can see a finished code before you type anything.</li>
      <li>Paste the address you want to open, including <code>https://</code>. Copy it from the address bar of the page you are on instead of typing it from memory.</li>
      <li>Choose a style. Black on white scans best; a dark teal or navy is fine if it stays clearly darker than the background.</li>
      <li>Watch the live preview next to the form. It redraws on every keystroke, so a typo usually shows up as a code that suddenly looks denser.</li>
      <li>Download the PNG for screens, the SVG for a printer, or the PDF for a plain A4 sheet. Keep the SVG: you can enlarge it to a poster without blurring a module.</li>
    </ol>
    <p>Keep the text short. A bare domain gives a small, open pattern with generous squares. Adding a campaign string such as <code>?utm_source=poster&amp;utm_medium=print</code> more than doubles the character count, packs the modules tighter and makes the code harder to read at a distance. If you need tracking, point the code at a short link you control and add the tracking there.</p>

    <h2 id="mistakes">The link mistakes that break a printed code</h2>
    <ul>
      <li><strong>A staging address.</strong> <code>staging.example.com</code> or an IP address works at your desk and dies when the site goes live. Print the address a customer will actually reach.</li>
      <li><strong>http:// instead of https://.</strong> Many phones warn before opening an insecure page, and some browsers refuse the redirect. Use the https version.</li>
      <li><strong>A page behind a login.</strong> A code that lands on a sign-in screen wastes the scan. If the page needs an account, say so in the text beside the code.</li>
      <li><strong>A trailing space or a capital letter.</strong> On the web <code>/Menu</code> and <code>/menu</code> can be two different pages. Paste, never retype.</li>
      <li><strong>A PDF where a page would do.</strong> Mobile browsers open PDFs in a viewer and some force a download. A normal page loads faster and can be edited later.</li>
    </ul>

    <h2 id="test">Test it the way a stranger will</h2>
    <p>Testing on the screen where you made the code proves almost nothing: the pixels are perfect and the distance is 30 cm. Do these five checks before the file goes to a printer.</p>
    <ol>
      <li><strong>Print one copy at the final size</strong> on ordinary paper, then pin it where it will hang.</li>
      <li><strong>Scan from the distance a real person stands.</strong> A table tent is read from about 40 cm, a poster from 1.5&ndash;2 metres, a shop window from 3 metres. If you have to lean in, the code is too small.</li>
      <li><strong>Use two phones</strong>, ideally one iPhone and one Android, because their camera apps crop and focus differently.</li>
      <li><strong>Read the address on screen before tapping it.</strong> That is what a cautious customer does, and it catches a wrong domain instantly.</li>
      <li><strong>Open the page logged out, on mobile data.</strong> Your office wifi may reach an internal copy that the public cannot.</li>
    </ol>
    <p>Scan it in dim light too: a matte print under a warm bulb is where glossy cards quietly stop working.</p>

    <h2 id="placing">Sizing and placing a link code</h2>
    <p>The rule that survives contact with real rooms: the code should be at least one tenth of the distance it is read from. At 2 metres that is 20 cm across; at 40 cm it is 4 cm. Leave the white margin &mdash; the quiet zone &mdash; untouched, and never let a designer crop it to make the layout look tidy.</p>
    <ul>
      <li>Put the readable address in small type underneath. It is the fallback when a camera refuses to cooperate.</li>
      <li>Avoid curved surfaces. A code wrapped around a bottle or a pole distorts and stops scanning.</li>
      <li>Print matte. Gloss reflects ceiling lights straight into the lens.</li>
      <li>Give the code its own space. A code crowded by a headline competes with everything else for the camera's attention.</li>
    </ul>

    <h2 id="later">When the link has to change</h2>
    <p>A code made here is static: the address lives inside the picture. If the page moves, the printed code keeps pointing at the old address, and the only fix is a new print.</p>
    <p>If the destination will change &mdash; a seasonal menu, a campaign page &mdash; point the code at a short link you own, such as <code>yourdomain.com/qr-menu</code>, and change where that redirect goes. One printed code, one editable target: the honest version of what paid services sell as a \"dynamic\" code.</p>
""",
            "faq": [
                ("Can I test a code without a phone?",
                 "Use the <a href=\"/#reader\">reader</a> on this site: upload the PNG and it shows the exact text inside. That catches a wrong URL but not camera focus, glare or distance, so still borrow a phone before the final print."),
                ("Should the code open my home page or a specific page?",
                 "The specific page. A home page forces the visitor to hunt for whatever the poster promised, and most people leave instead of hunting."),
                ("Does a longer link make the code bigger?",
                 "It makes each module smaller, because more characters need more squares in the same area. At a fixed print size the code becomes harder to scan, so either shorten the link or print larger."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR لرابط موقع وتختبره",
            "desc": "أنشئ رمز QR لرابط في دقيقة، ثم اختبره كما سيفعل غريب: هاتفان، ومسافة حقيقية، وتحقّق من العنوان الذي يفتحه الرمز بالضبط قبل الطباعة.",
            "lede": ("رمز الرابط أبسط رموز QR: يحمل عنوانًا واحدًا ولا شيء غيره. ولهذا أيضًا تفشل "
                     "كثير من الرموز المطبوعة، فالإنشاء سهل، وما يُهمله الناس هو فتح الرمز من مسافة "
                     "ثلاثة أمتار قبل إرسال الملف إلى المطبعة. هذا الدليل ينشئ الرمز ثم يختبره كما يلزم."),
            "body": """
    <h2 id="what-it-holds">ما الذي يحمله رمز الرابط فعلًا</h2>
    <p>يحمل رمز الرابط شيئًا واحدًا: العنوان كنص عادي، مثل <code>https://example.com/menu</code>. لا حساب ولا قاعدة بيانات ولا إعادة توجيه. يقرأ الهاتف الأحرف، ويتحقق من أنها تشبه عنوان موقع، ثم يعرض فتحها.</p>
    <p>وينتج عن ذلك أمران: الرمز يعمل ما دامت الصفحة تعمل، فيمكنك طباعته مرة ونسيانه. ولا يمكنك تعديله لاحقًا، فكل حرف &mdash; بما في ذلك حرف كبير في غير موضعه أو معامل تتبّع &mdash; يُجمَّد داخل نمط المربعات. ولهذا يستحق العنوان دقيقة تفكير قبل إنشاء الرمز.</p>

    <h2 id="make-it">أنشئ الرمز في خمس خطوات</h2>
    <ol>
      <li>افتح <a href="/?lang=ar#gen-url">مولّد الروابط</a>. يحتوي مسبقًا على عنوان هذا الموقع، فترى رمزًا مكتملًا قبل أن تكتب حرفًا.</li>
      <li>الصق العنوان الذي تريد فتحه، مع <code>https://</code>. انسخه من شريط عنوان الصفحة التي أنت عليها بدل كتابته من الذاكرة.</li>
      <li>اختر النمط. الأسود على الأبيض هو الأفضل للمسح، ودرجة داكنة من الفيروزي أو الكحلي مناسبة إن بقيت أغمق بوضوح من الخلفية. اترك شكل النقاط والزوايا مربعًا في المرة الأولى.</li>
      <li>راقب المعاينة الحية بجوار النموذج. فهي تُرسم مع كل ضغطة مفتاح، ويظهر الخطأ عادةً كرمز أصبح أكثر كثافة فجأة.</li>
      <li>نزّل PNG للشاشات والرسائل، أو SVG للمطبعة، أو PDF لورقة A4 عادية. واحتفظ بملف SVG: فهو الملف الذي تكبّره إلى ملصق كبير دون أن تتشوّه المربعات.</li>
    </ol>
    <p>أبقِ النص قصيرًا. فالنطاق وحده يعطي نمطًا صغيرًا مفتوحًا بمربعات كبيرة. أما إضافة نص حملة مثل <code>?utm_source=poster&amp;utm_medium=print</code> فتضاعف عدد الأحرف أكثر من مرتين، وتضغط المربعات، وتجعل الرمز أصعب قراءةً من بعيد. إن احتجت تتبّعًا، فوجّه الرمز إلى رابط قصير تملكه وأضف التتبّع هناك.</p>

    <h2 id="mistakes">أخطاء الروابط التي تُعطّل الرمز المطبوع</h2>
    <ul>
      <li><strong>عنوان بيئة تجريبية.</strong> <code>staging.example.com</code> أو عنوان IP يعمل على مكتبك ويتوقف عند نشر الموقع. اطبع العنوان الذي سيصل إليه العميل فعلًا.</li>
      <li><strong>‏http:// بدل https://.</strong> كثير من الهواتف تحذّر قبل فتح صفحة غير آمنة، وبعض المتصفحات ترفض إعادة التوجيه. استخدم نسخة https.</li>
      <li><strong>صفحة خلف تسجيل دخول.</strong> الرمز الذي يهبط على شاشة دخول يهدر المسح. إن كانت الصفحة تحتاج حسابًا فاكتب ذلك بجوار الرمز.</li>
      <li><strong>مسافة زائدة أو حرف كبير.</strong> على الويب قد يكون <code>/Menu</code> و<code>/menu</code> صفحتين مختلفتين. الصق ولا تعد الكتابة.</li>
      <li><strong>ملف PDF حيث تكفي صفحة.</strong> تفتح متصفحات الهاتف ملفات PDF في عارض، وبعضها يفرض التنزيل. والصفحة العادية أسرع تحميلًا وقابلة للتعديل لاحقًا.</li>
      <li><strong>سلسلة إعادات توجيه.</strong> ثلاث قفزات على اتصال ضعيف تبدو كعطل. إعادة توجيه واحدة إلى العنوان النهائي تكفي.</li>
    </ul>

    <h2 id="test">اختبره كما سيفعل غريب</h2>
    <p>الاختبار على الشاشة التي أنشأت عليها الرمز لا يثبت شيئًا تقريبًا: البكسلات مثالية والمسافة ثلاثون سنتيمترًا. نفّذ الفحوص الخمسة هذه قبل إرسال الملف إلى المطبعة.</p>
    <ol>
      <li><strong>اطبع نسخة واحدة بالحجم النهائي</strong> على ورق عادي، ثم علّقها حيث ستُعلَّق.</li>
      <li><strong>امسحه من المسافة التي يقف فيها إنسان حقيقي.</strong> تُقرأ بطاقة الطاولة من نحو 40 سم، والملصق من 1.5&ndash;2 متر، وواجهة المتجر من 3 أمتار. وإن اضطررت إلى الانحناء فالرمز صغير جدًا.</li>
      <li><strong>استخدم هاتفين</strong>، وأفضلها آيفون وأندرويد، لأن تطبيقات الكاميرا تقصّ وتركّز بشكل مختلف.</li>
      <li><strong>اقرأ العنوان على الشاشة قبل الضغط عليه.</strong> فهذا ما يفعله العميل الحذر، ويكشف النطاق الخاطئ فورًا.</li>
      <li><strong>افتح الصفحة دون تسجيل دخول وعلى بيانات الهاتف.</strong> فشبكة مكتبك قد تصل إلى نسخة داخلية لا يصل إليها الجمهور.</li>
    </ol>
    <p>وامسحه في إضاءة خفيفة أيضًا. فالطباعة المطفية تحت مصباح دافئ هي الحالة العادية في مطعم أو بهو، وهي الموضع الذي تتوقف فيه البطاقات اللامعة عن العمل بهدوء.</p>

    <h2 id="placing">الحجم والمكان</h2>
    <p>القاعدة التي تصمد في الأماكن الحقيقية: يجب ألا يقل عرض الرمز عن عُشر المسافة التي يُقرأ منها. فعلى مترين يكون 20 سم، وعلى 40 سم يكون 4 سم. واترك الهامش الأبيض &mdash; المنطقة الهادئة &mdash; كما هو، ولا تدع مصممًا يقصّه لتبدو البطاقة أنيقة.</p>
    <ul>
      <li>اكتب العنوان بخط صغير تحته. فهو البديل عندما ترفض الكاميرا التعاون.</li>
      <li>تجنّب الأسطح المنحنية. فالرمز الملتف حول زجاجة أو عمود يتشوّه ويتوقف عن المسح.</li>
      <li>اطبع على ورق مطفي. فاللمعان يعكس أضواء السقف مباشرة إلى العدسة.</li>
      <li>أعطِ الرمز مساحته. فالرمز المحاصر بعنوان كبير وصورة ينافس كل شيء على انتباه الكاميرا.</li>
    </ul>

    <h2 id="later">عندما يضطرك الأمر لتغيير الرابط</h2>
    <p>الرمز الذي تنشئه هنا ثابت: العنوان يعيش داخل الصورة. فإذا انتقلت الصفحة بقي الرمز المطبوع يشير إلى العنوان القديم، والحل الوحيد طباعة جديدة.</p>
    <p>وإذا كنت تتوقع تغيّر الوجهة &mdash; قائمة موسمية أو صفحة حملة أو نموذج حجز ينتقل كل عام &mdash; فوجّه الرمز إلى رابط قصير تملكه، مثل <code>yourdomain.com/qr-menu</code>، وغيّر وجهة ذلك الرابط. رمز مطبوع واحد ووجهة قابلة للتعديل. هذا هو الصدق وراء ما تبيعه الخدمات المدفوعة باسم رمز «متغيّر»، ولا يكلّف شيئًا سوى إبقاء إعادة التوجيه حيّة.</p>
""",
            "faq": [
                ("هل أستطيع اختبار الرمز دون هاتف؟",
                 "استخدم <a href=\"/?lang=ar#reader\">القارئ</a> في هذا الموقع: ارفع ملف PNG فيعرض النص الموجود داخله بالضبط. هذا يكشف العنوان الخاطئ، لكنه لا يحاكي تركيز الكاميرا ولا الانعكاس ولا المسافة، فاستعر هاتفًا قبل الطباعة النهائية."),
                ("هل يفتح الرمز صفحتي الرئيسية أم صفحة محددة؟",
                 "الصفحة المحددة. فالصفحة الرئيسية تفرض على الزائر البحث عن الشيء الذي وعد به الملصق، ومعظم الناس يغادرون بدل البحث."),
                ("هل يجعل الرابط الطويل الرمز أكبر؟",
                 "يجعل كل مربع أصغر، لأن أحرفًا أكثر تحتاج مربعات أكثر في المساحة نفسها. وعند حجم طباعة ثابت يصبح المسح أصعب، فإما أن تقصّر الرابط أو تطبع أكبر."),
            ],
        },
    },
]
