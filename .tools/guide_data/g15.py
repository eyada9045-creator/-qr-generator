# Guide 15 - why a QR code refuses to scan, and ten fixes.
GUIDES = [
    {
        "slug": "why-qr-code-not-scanning",
        "gen": None,
        "cat_en": "Troubleshooting",
        "cat_ar": "حل المشكلات",
        "card_en": "Ten fixes in the order worth trying, from print size to camera focus.",
        "card_ar": "عشرة حلول بالترتيب الذي يستحق التجربة، من حجم الطباعة إلى تركيز الكاميرا.",
        "cta_en": "Make a fresh code",
        "cta_ar": "أنشئ رمزًا جديدًا",
        "read": 8,
        "qr": {
            "text": "https://easyqr-73ydnd.freebuff.site/",
            "text_ar": "https://easyqr-73ydnd.freebuff.site/?lang=ar",
            "alt_en": "A clean high-contrast QR code that scans reliably",
            "alt_ar": "رمز QR نظيف عالي التباين يُمسح بموثوقية",
            "cap_en": ("<strong>The control case.</strong> Large, black on white, square modules, "
                       "four modules of white margin. If this one scans and yours does not, the "
                       "difference between the two pictures is the answer."),
            "cap_ar": ("<strong>الحالة المرجعية.</strong> كبير، أسود على أبيض، مربعات منتظمة، وهامش "
                       "أبيض بأربعة مربعات. فإن كان هذا يُمسح ورمزك لا يُمسح، فالفرق بين الصورتين "
                       "هو الجواب."),
        },
        "images": [
            {"out": "easyqr/img/guides/scan-fail-contrast.svg", "text": "https://blue-fig.example/menu",
             "fg": "#9aa4b2", "px": 600},
            {"out": "easyqr/img/guides/scan-fail-small.png", "format": "png",
             "text": "https://blue-fig.example/menu", "scale": 3},
        ],
        "en": {
            "title": "Why is my QR code not scanning? 10 fixes",
            "desc": ("Work through the ten real causes of a code that will not scan, in the order "
                     "worth trying, from print size and contrast to camera focus."),
            "lede": ("A QR code that will not scan is almost never a software problem. In order of "
                     "likelihood it is too small, too low in contrast, missing its white margin, "
                     "behind glass, or being scanned from the wrong distance. These ten fixes are "
                     "ordered so that the most common causes are eliminated first."),
            "body": """
    <h2 id="start">The thirty-second diagnosis</h2>
    <p>Before fixing anything, answer three questions. Does the code scan on another phone? Does another code scan on this phone? And does it scan on screen but not on paper?</p>
    <ul>
      <li><strong>Another phone works:</strong> the print is marginal &mdash; size, contrast, glare. Go to the printed-code fixes.</li>
      <li><strong>Another code works on this phone:</strong> the problem is your code, not the camera.</li>
      <li><strong>Screen works, paper does not:</strong> the print is the problem. Screens are always sharper and always lit from behind, which is why they flatter a bad print.</li>
    </ul>

    <h2 id="print-fixes">Fixes for the printed code</h2>

    <h3 class="guide-q" id="fix1">1. It is too small for the distance</h3>
    <p>A code must be at least one tenth of the distance it is read from. A 2.5&nbsp;cm code on a business card is fine at 25&nbsp;cm and hopeless on a poster read from two metres. Measure the printed width and compare it with the distance, not with how it looks on your desk.</p>

    <h3 class="guide-q" id="fix2">2. There is no white margin</h3>
    <p>The four-module quiet zone is part of the code. Cropping it, printing the code tight against a dark background, or letting a border touch the squares all remove the reference the camera needs to find the edges. Add white space around the code in the layout.</p>

    <h3 class="guide-q" id="fix3">3. The contrast is too low</h3>
    <p>Pale grey on white, yellow on white, or red on green can look perfectly legible to you and invisible to a camera sensor. Printed on grey kraft card, even black ink loses contrast. The figure below is a real code printed in a light grey: it scans on a bright screen and fails on paper.</p>
    <figure class="guide-figure">
      <img src="/img/guides/scan-fail-contrast.svg" alt="A QR code printed in light grey, with too little contrast to scan" width="600" height="600" loading="lazy">
      <figcaption><strong>Same content, too little contrast.</strong> Hold your phone further away and the pattern dissolves into a grey field. Print in black, or in a colour as dark as black.</figcaption>
    </figure>

    <h3 class="guide-q" id="fix4">4. It is damaged or dirty</h3>
    <p>A crease through the pattern, a coffee ring, a scuffed sticker or a scratched laminate all break modules. If the print is on a table that gets wiped, reprint rather than hope.</p>

    <h3 class="guide-q" id="fix5">5. It is glossy or curved</h3>
    <p>Gloss reflects ceiling lights straight into the lens, and a curved surface distorts the geometry. Matte laminate, flat mounting, and a stand that holds the card upright solve this. If a code is behind glass, tilt the phone until the reflection moves off it.</p>

    <h3 class="guide-q" id="fix6">6. The pattern is too dense</h3>
    <p>Long content means more modules in the same width, which makes each one smaller. A long tracking URL, a full menu or a vCard with a photo all produce dense codes. Shorten the content or print bigger: there is no third option. The small, dense PNG below fails for the same reason.</p>
    <figure class="guide-figure is-tiny is-pixel">
      <img src="/img/guides/scan-fail-small.png" alt="A small low-resolution PNG QR code that is too dense to scan" width="87" height="87" loading="lazy">
      <figcaption><strong>Too dense at this size.</strong> The margins are right and the colours are right; there simply are not enough pixels per module. Enlarge the file at the source, not in a layout program.</figcaption>
    </figure>

    <h2 id="phone-fixes">Fixes for the phone and the scan</h2>

    <h3 class="guide-q" id="fix7">7. You are too close, or too far</h3>
    <p>Phones have a minimum focus distance, often around 10&nbsp;cm. Holding the camera against the code gives a blur; holding it across a room gives a smudge. Start at 20&nbsp;cm and move slowly out.</p>

    <h3 class="guide-q" id="fix8">8. The lens or the app is the problem</h3>
    <p>Wipe the camera on a clean cloth &mdash; a thumbprint is enough to break autofocus. Close other apps if the camera is stuck. Use the built-in camera rather than a scanner app that asks for unusual permissions. If the phone is old, photograph the code and decode it in the <a href="/#reader">reader</a>.</p>

    <h3 class="guide-q" id="fix9">9. The screen is fighting you</h3>
    <p>Scanning a code from a screen has its own failures: brightness at 30%, a blue-light filter, an anti-glare film at the wrong angle. Turn the brightness up, hold the phone slightly off-axis, and use a second device rather than scanning your own screen.</p>

    <h3 class="guide-q" id="fix10">10. The data inside is wrong</h3>
    <p>If a phone reads the code but shows nonsense, the content is malformed: a missing <code>https://</code>, an unescaped semicolon, a vCard with commas in the wrong place, a typo. Decode it with the reader; the mistake is usually visible in the first few characters.</p>

    <h2 id="opens">It scans, but nothing opens</h2>
    <p>That is a different problem, and the code is fine: the destination is missing, private or slow. Check the link in a private browser window on mobile data. If the page needs a login, some phones show a blank screen and the guest assumes the code is broken.</p>

    <h2 id="prevent">Stop it happening again</h2>
    <ol>
      <li>Print one proof at the final size, on the final material, before the run.</li>
      <li>Scan it from the real distance, in the real light, on two phones.</li>
      <li>Keep four modules of white margin in the layout file, and tell the printer not to trim into it.</li>
      <li>Shorten the content: fewer characters, bigger modules, easier scans.</li>
      <li>Prefer matte finishes anywhere a code will be wiped, handled or lit from above.</li>
    </ol>
""",
            "faq": [
                ("Why is my QR code not scanning even though it looks fine?",
                 "The usual causes are size, contrast, a missing white margin or a glossy surface. Reprint it at 3 cm or more, in black on white with a clear border, then scan from 20-30 cm in good light."),
                ("Why does the code scan on my phone but not on a customer's?",
                 "Your phone has a better camera and you know the right distance. Most failures are marginal prints that work only under ideal conditions, so test on an older phone in ordinary light."),
                ("Can a QR code stop working over time?",
                 "The pattern does not change, but the ink fades, the laminate scratches and the destination can move. Test printed codes periodically, especially the ones that take payment."),
                ("Does a bigger logo make a code unscannable?",
                 "Above about a fifth of the width, yes, unless the code uses high error correction. The generator switches automatically when you add a logo; a design program does not."),
            ],
        },
        "ar": {
            "title": "لماذا لا يُمسح رمز QR؟ عشرة حلول عملية",
            "desc": "جرّب الأسباب الحقيقية العشرة لرمز لا يُمسح، بالترتيب الذي يستحق التجربة، من حجم الطباعة والتباين إلى تركيز الكاميرا، وخطوات الفحص السريع قبل إعادة الطباعة.",
            "lede": ("الرمز الذي لا يُمسح ليس مشكلة برمجية إلا نادرًا. وبحسب الاحتمال: صغير جدًا، أو "
                     "تباينه ضعيف، أو فقد هامشه الأبيض، أو خلف زجاج، أو يُمسح من مسافة خاطئة. وهذه "
                     "الحلول العشرة مرتبة بحيث تُستبعد الأسباب الأكثر شيوعًا أولًا."),
            "body": """
    <h2 id="start">تشخيص في ثلاثين ثانية</h2>
    <p>قبل أن تصلح شيئًا، أجب عن ثلاثة أسئلة: هل يُمسح الرمز نفسه على هاتف آخر؟ وهل يُمسح رمز آخر على هذا الهاتف؟ وهل يُمسح الرمز على الشاشة ولا يُمسح على الورق؟</p>
    <ul>
      <li><strong>هاتف آخر ينجح:</strong> الطبعة حدّية &mdash; حجم أو تباين أو انعكاس. انتقل إلى حلول الرمز المطبوع.</li>
      <li><strong>رمز آخر ينجح على هذا الهاتف:</strong> المشكلة في رمزك لا في الكاميرا.</li>
      <li><strong>الشاشة تنجح والورق لا:</strong> الطبعة هي المشكلة. فالشاشات دائمًا أحدّ وإضاءتها من خلفها، ولهذا تُجمّل الطبعة السيئة.</li>
    </ul>

    <h2 id="print-fixes">حلول الرمز المطبوع</h2>

    <h3 class="guide-q" id="fix1">1. صغير جدًا للمسافة</h3>
    <p>يجب ألا يقل عرض الرمز عن عُشر المسافة التي يُقرأ منها. فر مز مقاس 2.5 سم على بطاقة عمل مناسب على 25 سم، وميئوس منه على ملصق يُقرأ من مترين. قِس العرض المطبوع وقارنه بالمسافة، لا بمظهره على مكتبك.</p>

    <h3 class="guide-q" id="fix2">2. لا هامش أبيض</h3>
    <p>المنطقة الهادئة بعرض أربعة مربعات جزء من الرمز. وقصّها، أو طباعة الرمز ملاصقًا لخلفية داكنة، أو جعل إطار يلمس المربعات &mdash; كل ذلك يزيل المرجع الذي تحتاجه الكاميرا لتجد الحدود. أضف فراغًا أبيض حول الرمز في التخطيط.</p>

    <h3 class="guide-q" id="fix3">3. التباين ضعيف</h3>
    <p>رمادي فاتح على أبيض، أو أصفر على أبيض، أو أحمر على أخضر، قد يبدو واضحًا لك وغير مرئي لمستشعر الكاميرا. وعلى ورق كرافت رمادي يفقد الحبر الأسود تباينه أيضًا. والصورة التالية رمز حقيقي مطبوع برمادي فاتح: يُمسح على شاشة ساطعة ويفشل على الورق.</p>
    <figure class="guide-figure">
      <img src="/img/guides/scan-fail-contrast.svg" alt="رمز QR مطبوع برمادي فاتح بتباين غير كافٍ للمسح" width="600" height="600" loading="lazy">
      <figcaption><strong>المحتوى نفسه، وتباين أقل من اللازم.</strong> أبعد هاتفك قليلًا فيذوب النمط في حقل رمادي. اطبع بالأسود، أو بلون داكن كالأسود.</figcaption>
    </figure>

    <h3 class="guide-q" id="fix4">4. تالف أو متسخ</h3>
    <p>ثنية تمر بالنمط، أو حلقة فنجان، أو ملصق مخدوش، أو تغليف مجروح &mdash; كلها تكسر مربعات. وإن كانت الطبعة على طاولة تُمسح، فأعد الطباعة بدل الأمل: الرمز على حدّ الفشل ينجح لمن صنعه ويفشل عند العميل.</p>

    <h3 class="guide-q" id="fix5">5. لامع أو منحنٍ</h3>
    <p>يعكس اللمعان أضواء السقف إلى العدسة، ويشوّه السطح المنحني الهندسة. والتغليف المطفي والتثبيت المستوي والحامل الذي يرفع البطاقة تحل ذلك. وإن كان الرمز خلف زجاج فأمل الهاتف حتى يزول الانعكاس عنه.</p>

    <h3 class="guide-q" id="fix6">6. النمط كثيف جدًا</h3>
    <p>المحتوى الطويل يعني مربعات أكثر في العرض نفسه، فتصغر كل مربعة. ورابط تتبّع طويل أو قائمة كاملة أو بطاقة تواصل بصورة تنتج رموزًا كثيفة. قصّر المحتوى أو اطبع أكبر؛ ولا خيار ثالث. وملف PNG الصغير الكثيف التالي يفشل للسبب نفسه.</p>
    <figure class="guide-figure is-tiny is-pixel">
      <img src="/img/guides/scan-fail-small.png" alt="ملف PNG صغير منخفض الدقة لرمز كثيف لا يُمسح" width="87" height="87" loading="lazy">
      <figcaption><strong>كثيف جدًا بهذا الحجم.</strong> الهوامش صحيحة والألوان صحيحة؛ لكن البكسلات لكل مربع غير كافية. كبّر الملف من المصدر لا في برنامج تخطيط.</figcaption>
    </figure>

    <h2 id="phone-fixes">حلول الهاتف والمسح</h2>

    <h3 class="guide-q" id="fix7">7. قريب جدًا أو بعيد جدًا</h3>
    <p>للهواتف حدّ أدنى للتركيز، غالبًا نحو 10 سم. فإلصاق الكاميرا بالرمز يعطي ضبابًا، ورفعها عبر الغرفة يعطي لطخة. ابدأ من 20 سم، ثبّت لحظتين، ثم ابتعد ببطء.</p>

    <h3 class="guide-q" id="fix8">8. العدسة أو التطبيق</h3>
    <p>امسح الكاميرا بقطعة قماش نظيفة &mdash; فبصمة إصبع تكفي لتعطيل التركيز التلقائي. وأغلق التطبيقات الأخرى إن علقت الكاميرا. واستخدم الكاميرا المدمجة لا تطبيق مسح يطلب أذونًا غريبة. وإن كان الهاتف قديمًا فجرّب طريق الرفع: صوّر الرمز وفكّ الصورة في <a href="/?lang=ar#reader">القارئ</a>.</p>

    <h3 class="guide-q" id="fix9">9. الشاشة تعاندك</h3>
    <p>لمسح رمز من شاشة أعطاله الخاصة: سطوع على 30%، أو مرشّح للضوء الأزرق، أو فيلم مقاوم للانعكاس بزاوية خاطئة، أو وميض تحديث. ارفع السطوع، وأمسك الهاتف بزاوية بعيدة قليلًا عن العمود، واستخدم جهازًا ثانيًا بدل محاولة مسح شاشتك.</p>

    <h3 class="guide-q" id="fix10">10. البيانات داخله خاطئة</h3>
    <p>إن قرأ الهاتف الرمز وعرض كلامًا غير مفهوم فالمحتوى مشوّه: <code>https://</code> ناقص، أو اسم شبكة فيه فاصلة منقوطة غير مهرَّبة، أو بطاقة تواصل بفواصل في غير موضعها، أو رابط بخطأ إملائي. افكّ الرمز بالقارئ واقرأ النص؛ فالخطأ يظهر عادةً في أول أحرف قليلة.</p>

    <h2 id="opens">يُمسح ولا يُفتح شيء</h2>
    <p>هذه مشكلة أخرى، والرمز سليم. فالوجهة مفقودة أو خاصة أو بطيئة. تحقق من الرابط في نافذة تصفح خاصة على بيانات الهاتف. وإن كانت الصفحة تحتاج تسجيل دخول فبعض الهواتف يعرض شاشة بيضاء ويظن الضيف أن الرمز معطّل. وإن كان العنوان على نطاق انتهت صلاحيته أو انتقل، فلا يصلحه إلا رمز جديد.</p>

    <h2 id="prevent">لئلا يتكرر</h2>
    <ol>
      <li>اطبع نسخة تجريبية واحدة بالحجم النهائي وعلى المادة النهائية قبل الطبعة.</li>
      <li>امسحها من المسافة الحقيقية وفي الإضاءة الحقيقية وعلى هاتفين.</li>
      <li>أبقِ هامشًا أبيض بأربعة مربعات في ملف التخطيط، وأخبر المطبعة ألا تقصّ فيه.</li>
      <li>قصّر المحتوى: أحرف أقل، ومربعات أكبر، ومسح أسهل.</li>
      <li>فضّل التشطيبات المطفية في كل مكان يُمسح فيه الرمز أو يُلمس أو يُضاء من أعلى.</li>
    </ol>
""",
            "faq": [
                ("لماذا يُمسح الرمز على هاتفي لا على هاتف العميل؟",
                 "هاتفك كاميرا أفضل وأنت تعرف المسافة الصحيحة. ومعظم حالات الفشل طبعات حدّية تعمل في الظروف المثالية فقط، فاختبر على هاتف أقدم وفي إضاءة عادية."),
                ("هل يمكن أن يتوقف رمز QR عن العمل مع الوقت؟",
                 "لا يتغير النمط، لكن الحبر يبهت والتغليف يُجرح والوجهة قد تنتقل. افحص الرموز المطبوعة دوريًا، خصوصًا التي تستلم الدفع."),
                ("هل يجعل الشعار الكبير الرمز غير قابل للمسح؟",
                 "فوق نحو خُمس العرض نعم، إلا إن استخدم الرمز تصحيح أخطاء عالٍ. والمولّد يبدّل تلقائيًا عند إضافة شعار، وبرنامج التصميم لا يفعل."),
            ],
        },
    },
]
