# Guide 11 - PNG vs SVG vs PDF for QR codes.
GUIDES = [
    {
        "slug": "png-svg-pdf-qr-formats",
        "gen": None,
        "cat_en": "Printing",
        "cat_ar": "الطباعة",
        "card_en": "Which download to pick for a screen, a card or a poster, and why it matters.",
        "card_ar": "أي صيغة تختار لشاشة أو بطاقة أو ملصق، ولماذا يهم ذلك.",
        "cta_en": "Open the generators",
        "cta_ar": "افتح المولّدات",
        "read": 7,
        "qr": {
            "text": "https://blue-fig.example/menu",
            "text_ar": "https://blue-fig.example/menu",
            "alt_en": "A sample QR code used to compare file formats",
            "alt_ar": "رمز QR نموذجي لمقارنة صيغ الملفات",
            "cap_en": ("<strong>The same code in two formats.</strong> The figures below show this "
                       "exact code as a small PNG stretched to fill a page and as a vector SVG. The "
                       "content is identical; only the file type differs."),
            "cap_ar": ("<strong>الرمز نفسه بصيغتين.</strong> تعرض الصور التالية هذا الرمز بالضبط "
                       "كملف PNG صغير ممدود ليملأ الصفحة، وكملف SVG متجه. فالمحتوى متطابق، والفرق "
                       "في نوع الملف فقط."),
        },
        "images": [
            {"out": "easyqr/img/guides/format-png-116.png", "format": "png",
             "text": "https://blue-fig.example/menu", "scale": 4},
            {"out": "easyqr/img/guides/format-svg.svg",
             "text": "https://blue-fig.example/menu", "px": 600},
        ],
        "en": {
            "title": "PNG vs SVG vs PDF: which QR format to use",
            "desc": ("Pick the right file before you send a code to a printer. What each format is "
                     "good at, the DPI myth, and how to resize without ruining a code."),
            "lede": ("The three downloads contain the same code. They differ in how the image is "
                     "stored, which decides whether it still looks sharp when someone scales it up. "
                     "Choosing badly is the most common way a perfectly good code arrives at a "
                     "printer as a blurry square."),
            "body": """
    <h2 id="short-answer">The short answer</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>Where it goes</th><th>Download</th><th>Why</th></tr></thead>
        <tbody>
          <tr><td>Website, email, social post</td><td>PNG</td><td>Universally supported, small, and screens never need more pixels than the PNG already has.</td></tr>
          <tr><td>Business card, flyer, menu stand</td><td>SVG</td><td>Vector: the printer scales it to any size with perfect edges.</td></tr>
          <tr><td>A4 sheet, quick office print</td><td>PDF</td><td>A ready page with the code already centred at a printable size.</td></tr>
          <tr><td>Poster, banner, signage</td><td>SVG</td><td>The only format that survives a two-metre print without softening.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="png">PNG: pixels, and the DPI myth</h2>
    <p>A PNG is a grid of coloured pixels. A 400&nbsp;px download is 400 pixels wide, full stop; if a designer places it across 20&nbsp;cm, each pixel becomes half a millimetre and the modules get ragged edges.</p>
    <p>Printers talk about DPI, but what a QR code actually needs is pixels per module. A short code is 25&ndash;33 modules wide, so a 400&nbsp;px PNG gives roughly 12&ndash;16 pixels per module &mdash; plenty for a screen, thin for print, useless for a poster. If you must print from a PNG, choose the 1000&nbsp;px download.</p>
    <figure class="guide-figure is-wide is-pixel">
      <img src="/img/guides/format-png-116.png" alt="A 116 pixel PNG QR code stretched to fill the width, showing jagged edges" width="116" height="116" loading="lazy">
      <figcaption><strong>A 116&nbsp;px PNG, stretched.</strong> Every module is now several soft pixels wide and the finder patterns have lost their sharp corners. This is exactly what happens when a small PNG is enlarged in Word or Canva. <a href="/img/guides/format-png-116.png" download>Download this PNG</a> and try scanning it at this size to see the effect for yourself.</figcaption>
    </figure>

    <h2 id="svg">SVG: the right default for print</h2>
    <p>An SVG stores shapes, not pixels: "draw a square here, this big". A printer renders it at its own resolution, so a 4&nbsp;cm card and a 2&nbsp;m banner come from the same file and both are sharp.</p>
    <p>It also means the file is tiny and editable. A designer can change the colour, move it in a layout, or place it in a print-ready PDF without ever resampling it. If you are sending artwork to a professional printer, this is what they want.</p>
    <figure class="guide-figure is-wide">
      <img src="/img/guides/format-svg.svg" alt="The same QR code as a vector SVG, sharp at full width" width="600" height="600" loading="lazy">
      <figcaption><strong>The same code as a vector.</strong> Identical pattern, identical address, but every edge stays crisp at any size. <a href="/img/guides/format-svg.svg" download>Download this SVG</a> and open it in a browser: zooming does not soften it.</figcaption>
    </figure>

    <h2 id="pdf">PDF: one page, ready to print</h2>
    <p>The PDF from this site is a single A4 page with the code placed at 120&nbsp;mm and a wide margin. It exists for the case where nobody is going to open a design program: print it, cut it out, tape it up.</p>
    <ul>
      <li><strong>Use it for:</strong> a quick table sign, a temporary notice, a proof to test with a phone before a real print run.</li>
      <li><strong>Do not use it for:</strong> anything a professional printer will handle, where they will want the SVG or a vector placed in their own layout.</li>
      <li><strong>Do not scale the PDF up</strong> in a print dialog to fill a poster; place the SVG instead and let it stay vector.</li>
    </ul>

    <h2 id="resize">Scaling without ruining a code</h2>
    <ol>
      <li>Never enlarge a PNG in a layout program. Replace it with the SVG at the new size.</li>
      <li>If you only have the PNG, go back to the generator and download the 1000&nbsp;px version rather than upscaling the small one.</li>
      <li>Do not "enhance" or sharpen an enlarged code. Filters blur module edges and make scanning worse, not better.</li>
      <li>Do not let a program resample the code with a soft interpolation; a QR code contains no smooth curves, only hard edges.</li>
    </ol>

    <h2 id="test">Test the actual file, not the preview</h2>
    <p>Scan the downloaded file from the screen it will be printed from, then scan the printed proof. A PDF and an SVG can look identical on screen and print differently: one printer may add a border, another may shrink the page to fit. Compare the printed size against the size you asked for, and keep the white margin intact.</p>
""",
            "faq": [
                ("Which format should I email to a print shop?",
                 "The SVG. It carries the pattern as shapes and the shop can place it at any size. Add a note with the exact printed width you want and the minimum quiet zone."),
                ("Is a 1000 px PNG enough for a business card?",
                 "Usually yes: at 3&nbsp;cm across, 1000 pixels gives about 30 pixels per module, far more than a printer needs. The SVG is still the safer choice."),
                ("Why does my PNG look fine on screen but blurry in print?",
                 "Because a screen is forgiving and a printer is not. The screen shows the image at roughly its own pixel size, while print spreads those same pixels over paper at a much higher resolution."),
            ],
        },
        "ar": {
            "title": "‏PNG أم SVG أم PDF: أي صيغة تنزّل لرمز QR للطباعة وللشاشات",
            "desc": "اختر الملف الصحيح قبل أن ترسل الرمز إلى المطبعة: ما تتفوق فيه كل صيغة، وخرافة DPI، وكيف تغيّر الحجم دون إتلاف الرمز، وأي صيغة تختار للمتجر الإلكتروني.",
            "lede": ("التنزيلات الثلاثة تحتوي الرمز نفسه، لكنها تختلف في طريقة تخزين الصورة، وهذا "
                     "يحدد إن كانت ستبدو حادة حين يكبّرها أحد. والاختيار الخاطئ هو أكثر طريقة شائعة "
                     "ليصل رمز سليم إلى المطبعة مربعًا ضبابيًا."),
            "body": """
    <h2 id="short-answer">الجواب القصير</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>إلى أين يذهب</th><th>نزّل</th><th>لماذا</th></tr></thead>
        <tbody>
          <tr><td>موقع أو بريد أو منشور</td><td>PNG</td><td>مدعوم في كل مكان، وصغير، والشاشات لا تحتاج بكسلًا أكثر مما يملكه الملف.</td></tr>
          <tr><td>بطاقة عمل أو منشور أو حامل قائمة</td><td>SVG</td><td>متجه: تكبّره المطبعة إلى أي حجم بحدود مثالية.</td></tr>
          <tr><td>ورقة A4 وطباعة مكتب سريعة</td><td>PDF</td><td>صفحة جاهزة والرمز في وسطها بحجم قابل للطباعة.</td></tr>
          <tr><td>ملصق أو لافتة أو لوحة كبيرة</td><td>SVG</td><td>الصيغة الوحيدة التي تصمد في طباعة مترين دون تليين.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="png">‏PNG: بكسلات وخرافة DPI</h2>
    <p>ملف PNG شبكة من البكسلات الملوّنة. فتنزيل 400 بكسل عرضه 400 بكسل، وانتهى الأمر؛ وإن وضعه مصمم على 20 سم صار كل بكسل نصف مليمتر وتخشّنت حواف المربعات.</p>
    <p>تتحدث المطابع عن DPI، لكن ما يحتاجه رمز QR فعلًا هو عدد البكسلات لكل مربع. فالرمز القصير عرضه 25&ndash;33 مربعًا، فملف 400 بكسل يعطي نحو 12&ndash;16 بكسلًا للمربع &mdash; كثير لشاشة، وقليل للطباعة، وعديم الفائدة لملصق. وإن اضطررت للطباعة من PNG فاختر تنزيل 1000 بكسل.</p>
    <figure class="guide-figure is-wide is-pixel">
      <img src="/img/guides/format-png-116.png" alt="ملف PNG بحجم 116 بكسل ممدود لعرض الصفحة، وتظهر حوافه متعرجة" width="116" height="116" loading="lazy">
      <figcaption><strong>ملف PNG بحجم 116 بكسل، ممدودًا.</strong> صار كل مربع عدة بكسلات طرية، وفقدت أنماط الزوايا حدودها الحادة. وهذا بالضبط ما يحدث حين يُكبَّر ملف صغير في Word أو Canva. <a href="/img/guides/format-png-116.png" download>نزّل هذا الملف</a> وجرّب مسحه بهذا الحجم لترى الأثر بنفسك.</figcaption>
    </figure>

    <h2 id="svg">‏SVG: الخيار الافتراضي للطباعة</h2>
    <p>يخزّن SVG الأشكال لا البكسلات: «ارسم مربعًا هنا بهذا الحجم». وتصيّره المطبعة بدقتها، فيخرج مقاس 4 سم ولافتة مترين من الملف نفسه وكلاهما حاد.</p>
    <p>ولهذا أيضًا يكون الملف صغيرًا وقابلًا للتحرير. يستطيع مصمم تغيير اللون أو تحريكه داخل تخطيط أو وضعه في ملف طباعة دون إعادة أخذ عينات منه. وإن كنت ترسل العمل إلى مطبعة احترافية فهذا ما تريده.</p>
    <figure class="guide-figure is-wide">
      <img src="/img/guides/format-svg.svg" alt="الرمز نفسه بصيغة SVG متجهة، حاد بكامل العرض" width="600" height="600" loading="lazy">
      <figcaption><strong>الرمز نفسه متجهًا.</strong> النمط نفسه والعنوان نفسه، لكن كل حد يبقى حادًا بأي حجم. <a href="/img/guides/format-svg.svg" download>نزّل هذا الملف</a> وافتحه في المتصفح: التكبير لا يُليّنه.</figcaption>
    </figure>

    <h2 id="pdf">‏PDF: صفحة واحدة جاهزة للطباعة</h2>
    <p>ملف PDF من هذا الموقع صفحة A4 واحدة والرمز فيها بعرض 120 مم وهامش واسع. ووُجد للحالة التي لن يفتح فيها أحد برنامج تصميم: اطبع، اقصص، ألصق.</p>
    <ul>
      <li><strong>استخدمه لـ:</strong> لافتة طاولة سريعة، أو إشعار مؤقت، أو نسخة تجربتها بهاتف قبل الطبعة الحقيقية.</li>
      <li><strong>لا تستخدمه لـ:</strong> أي عمل ستتولاه مطبعة احترافية، فهي تريد SVG أو ملفًا متجهًا داخل تخطيطها.</li>
      <li><strong>لا تكبّر PDF</strong> في نافذة الطباعة ليملأ ملصقًا؛ ضع SVG بدلًا منه ليبقى متجهًا.</li>
    </ul>

    <h2 id="resize">تغيير الحجم دون إتلاف الرمز</h2>
    <ol>
      <li>لا تكبّر PNG في برنامج تخطيط أبدًا. استبدله بـSVG بالحجم الجديد.</li>
      <li>وإن لم يكن لديك إلا PNG، فارجع إلى المولّد ونزّل نسخة 1000 بكسل بدل تكبير الصغيرة.</li>
      <li>لا «تحسّن» الرمز المكبَّر ولا تحدّده. فالفلاتر تُليّن حواف المربعات وتزيد المسح سوءًا.</li>
      <li>ولا تدع برنامجًا يعيد أخذ عينات الرمز باستيفاء ناعم؛ فر موز QR لا يحتوي منحنيات ناعمة بل حدودًا حادة.</li>
    </ol>

    <h2 id="test">اختبر الملف نفسه لا المعاينة</h2>
    <p>امسح الملف المنزَّل من الشاشة التي ستُطبع منها، ثم امسح النسخة المطبوعة. فقد يبدو PDF وSVG متطابقين على الشاشة ويطبعان مختلفين: مطبعة تضيف إطارًا، وأخرى تصغّر الصفحة لتلائم. قارن الحجم المطبوع بالحجم الذي طلبته، واحفظ الهامش الأبيض كما هو.</p>
    <h2 id="send-print-ar">ما ترسله إلى المطبعة</h2>
    <p>أرسل ملف SVG مع رسالة قصيرة تحدد أربعة أمور: العرض المطبوع بالسنتيمتر، والهامش الأبيض الذي يجب ألا يُقص، ولون الخلفية، وأن الرمز يجب أن يبقى متجهًا دون تحويله إلى صورة نقطية. هذه الرسالة تمنع معظم إعادات الطباعة.</p>
    <p>واطلب نسخة تجريبية مطبوعة على المادة النهائية قبل الطبعة الكاملة، وامسحها بالهاتف في إضاءة المكان نفسه. فالورق المطفي واللامع يبدوان متطابقين على الشاشة ويختلفان تمامًا في اليد.</p>
    <p>وإن لم تكن متأكدًا أن المطبعة ستحافظ على الملف متجهًا، أضف جملة واحدة إلى الطلب: «الرجاء طباعة ملف SVG كما هو دون تحويله إلى صورة». وفي نسخة PDF المطبوعة يمكنك التحقق: قرّب المسافة كثيرًا، فإن ظهرت حواف المربعات مستقيمة فذاك ناقل متجه، وإن ظهرت مدرّجة أو ضبابية فقد حُوّل إلى صورة، وهذا سبب وجيه لطلب النسخة التجريبية قبل الطبعة الكاملة.</p>
""",
            "faq": [
                ("أي صيغة أرسلها إلى مطبعة؟",
                 "‏SVG. فهو يحمل النمط أشكالًا وتضعه المطبعة بأي حجم. وأضف ملاحظة بالعرض المطبوع المطلوب والهامش الأدنى."),
                ("هل يكفي PNG بحجم 1000 بكسل لبطاقة عمل؟",
                 "عادةً نعم: على عرض 3 سم يعطي 1000 بكسل نحو 30 بكسلًا للمربع، أي أكثر بكثير مما تحتاجه المطبعة. ومع ذلك يبقى SVG الخيار الأسلم."),
                ("لماذا يبدو ملف PNG جيدًا على الشاشة وضبابيًا في الطباعة؟",
                 "لأن الشاشة متسامحة والمطبعة لا. فالشاشة تعرض الصورة بمقاس بكسلاتها تقريبًا، أما الطباعة فتنشر البكسلات نفسها على ورق بدقة أعلى بكثير."),
            ],
        },
    },
]
