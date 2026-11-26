# Guide 12 - printed size, contrast and quiet zone.
GUIDES = [
    {
        "slug": "printed-qr-code-size-contrast-quiet-zone",
        "gen": None,
        "cat_en": "Printing",
        "cat_ar": "الطباعة",
        "card_en": "How big, how dark and how much white space a printed code really needs.",
        "card_ar": "كم يجب أن يكون كبيرًا وداكنًا وكم من الفراغ الأبيض يحتاج الرمز فعلًا.",
        "cta_en": "Make a code to print",
        "cta_ar": "أنشئ رمزًا للطباعة",
        "read": 8,
        "qr": {
            "text": "https://easyqr-73ydnd.freebuff.site/guides/printed-qr-code-size-contrast-quiet-zone",
            "text_ar": "https://easyqr-73ydnd.freebuff.site/ar/guides/printed-qr-code-size-contrast-quiet-zone",
            "alt_en": "A QR code used to show correct size, contrast and quiet zone",
            "alt_ar": "رمز QR لبيان الحجم والتباين والهامش الصحيح",
            "cap_en": ("<strong>A well-behaved code.</strong> Dark on white, square modules, and a "
                       "white border of four modules on every side. The border is not padding added "
                       "by the design &mdash; it is part of the code, and it is the first thing that "
                       "disappears when a layout is tightened."),
            "cap_ar": ("<strong>رمز سليم السلوك.</strong> داكن على أبيض، ومربعات منتظمة، وإطار أبيض "
                       "بعرض أربعة مربعات من كل جهة. وهذا الإطار ليس حشوًا أضافه التصميم &mdash; إنه "
                       "جزء من الرمز، وأول ما يختفي حين يُضغط التخطيط."),
        },
        "en": {
            "title": "QR code size for print: how big should it really be?",
            "desc": ("The distance rule for print size, the white border a code cannot scan without, "
                     "and the contrast mistakes that look fine on a screen."),
            "lede": ("Almost every \"the code does not work\" complaint is one of three things: it is "
                     "too small for the distance it is read from, it has no white border, or it is "
                     "printed in colours the camera cannot separate. None of these needs new "
                     "software. All three need five minutes with a ruler."),
            "body": """
    <h2 id="distance">The distance rule</h2>
    <p>A code must be at least one tenth of the distance it is scanned from. That single rule covers most of what people get wrong:</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>Where it is read</th><th>Typical distance</th><th>Minimum width</th></tr></thead>
        <tbody>
          <tr><td>Table tent, business card, till display</td><td>30&ndash;50 cm</td><td>3&ndash;5 cm</td></tr>
          <tr><td>Counter card, poster at eye level</td><td>1&ndash;1.5 m</td><td>10&ndash;15 cm</td></tr>
          <tr><td>Wall poster, shop window</td><td>2&ndash;3 m</td><td>20&ndash;30 cm</td></tr>
          <tr><td>Banner, vehicle, building sign</td><td>5&ndash;10 m</td><td>50&ndash;100 cm</td></tr>
        </tbody>
      </table>
    </div>
    <p>The rule assumes a short code. A URL with a long campaign string has more modules in the same width, which makes each module smaller; add about a third to the width for every doubling of the text. When in doubt, print bigger &mdash; a large code costs nothing extra.</p>

    <h2 id="quiet">The quiet zone is part of the code</h2>
    <p>Every QR code needs a clear margin of white around it, four modules wide, so the camera can find where the code starts. The white border in the figure above is that margin: it is written into the pattern, not added by a designer.</p>
    <p>It is also the first thing to disappear. A card is tidied up by cropping the code to its outer black squares, a designer puts a thin frame "for balance", a dark background runs right up to the edge. Each of those removes the reference the camera uses.</p>
    <ul>
      <li><strong>Keep four modules of white</strong> on all four sides. At 4&nbsp;cm wide, that is roughly 5&nbsp;mm each side.</li>
      <li><strong>Place the code on white,</strong> or put a white panel behind it if the design is dark.</li>
      <li><strong>Never put a border line against the pattern.</strong> A frame outside the white margin is fine; a frame touching the squares is not.</li>
      <li><strong>Watch the bleed.</strong> If the card is trimmed, the trim must not eat into the margin.</li>
    </ul>

    <h2 id="contrast">Contrast: dark code, light background</h2>
    <p>Cameras look for a difference in brightness, not the colour itself. A code must be clearly darker than the background; roughly a 4:1 brightness ratio is the practical minimum, and plain black on white is about 21:1.</p>
    <ul>
      <li><strong>Dark on light, never the reverse</strong> for print. An inverted code (light modules on a dark background) is read by some phones and not others, which is the worst possible outcome.</li>
      <li><strong>Colour is fine if it stays dark.</strong> Navy, deep teal, forest green and plum all work. Pale yellow, sky blue and most pastels do not.</li>
      <li><strong>Beware low-contrast combinations</strong> such as red on green or orange on white: they look different to a sensor than to your eye.</li>
      <li><strong>Transparent PNGs are a trap.</strong> A code with no background shows whatever sits behind it, so on a dark page the modules vanish. Export with a white background.</li>
    </ul>

    <h2 id="surface">Surface, light and ink</h2>
    <p>A perfect file still fails on the wrong material. Matte paper or matte laminate is the safe choice; gloss reflects ceiling lights and windows straight back into the camera. Avoid curved surfaces: a code wrapped round a bottle or a pole distorts, and distortion is what the error correction cannot fix.</p>
    <p>Check the ink too. A cheap inkjet print on thin paper can look grey rather than black, and a code printed on kraft card or coloured stock loses contrast even when the file was fine.</p>

    <h2 id="too-small">How small is too small</h2>
    <p>The figure below is the same code, shown at about the size it would be if you shrank it to fit a crowded business card layout. Try to scan it from a normal reading distance and you will feel what a customer feels.</p>
    <figure class="guide-figure is-tiny">
      <img src="/img/guides/printed-qr-code-size-contrast-quiet-zone.svg" alt="The same QR code shown very small" width="600" height="600" loading="lazy">
      <figcaption><strong>Same code, too small.</strong> At this size the modules merge on a phone camera and the pattern becomes a grey smudge. A code this size might still scan with a perfect lens at 10&nbsp;cm, which is exactly why testing it yourself is misleading.</figcaption>
    </figure>

    <h2 id="test">A five-minute print check</h2>
    <ol>
      <li>Print one copy at the final size on the final material.</li>
      <li>Measure the printed width with a ruler and compare it with the table above.</li>
      <li>Scan from the intended distance, in the room's own lighting, with the sheet taped in place.</li>
      <li>Try it on two phones, and once with the light behind the phone rather than behind the code.</li>
      <li>Look at the margin: is there white on every side, including after trimming?</li>
    </ol>

    <h2 id="mistakes">Mistakes that survive design review</h2>
    <ul>
      <li><strong>A logo over the code</strong> without switching to high error correction. The generator does this for you; a design program does not.</li>
      <li><strong>The code shrunk to balance the layout.</strong> Rearrange the text instead.</li>
      <li><strong>"It scans on my phone."</strong> Your phone has a good camera and you know where to point it. Test on an old phone, in poor light.</li>
      <li><strong>Printing on a coloured brand background</strong> because it looks better. Add a white panel.</li>
      <li><strong>A screen preview at 300%.</strong> Zooming in proves nothing about print size; only the ruler does.</li>
    </ul>
""",
            "faq": [
                ("What is the best QR code size for print?",
                 "At least 2 x 2 cm for a code read at arm's length, such as a table card, and 3 x 3 cm or more for a wall or window read from a step back. When in doubt, print bigger and keep the white border."),
                ("Can a QR code be too large?",
                 "Practically no. Very large codes are scanned from further away, where the 10:1 rule still holds. The only real limit is fitting the pattern into the design."),
                ("Does a code need to be black and white?",
                 "No, but it needs strong brightness contrast. Dark teal on white works well; light grey on white, or any inverted scheme, does not."),
                ("Why did my code stop scanning after it was laminated?",
                 "Glossy laminate reflects light into the camera. Use matte laminate, or scan from an angle where the reflection is not over the code."),
            ],
        },
        "ar": {
            "title": "كم يجب أن يكون حجم رمز QR المطبوع؟ الحجم والتباين والهامش",
            "desc": "قاعدة المسافة لحجم الطباعة، والإطار الأبيض الذي لا يُمسح الرمز بدونه، وأخطاء التباين التي تبدو جيدة على الشاشة وتفشل على الورق قبل الطباعة.",
            "lede": ("معظم شكاوى «الرمز لا يعمل» واحدة من ثلاثة: صغير جدًا للمسافة التي يُقرأ منها، "
                     "أو بلا إطار أبيض، أو مطبوع بألوان لا تفصلها الكاميرا. ولا يحتاج أي منها "
                     "برنامجًا جديدًا، بل خمس دقائق بمسطرة."),
            "body": """
    <h2 id="distance">قاعدة المسافة</h2>
    <p>يجب ألا يقل عرض الرمز عن عُشر المسافة التي يُمسح منها. وهذه القاعدة وحدها تغطي معظم الأخطاء:</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>أين يُقرأ</th><th>المسافة المعتادة</th><th>أدنى عرض</th></tr></thead>
        <tbody>
          <tr><td>حامل طاولة أو بطاقة عمل أو شاشة صندوق</td><td>30&ndash;50 سم</td><td>3&ndash;5 سم</td></tr>
          <tr><td>بطاقة منضدة أو ملصق بمستوى النظر</td><td>1&ndash;1.5 متر</td><td>10&ndash;15 سم</td></tr>
          <tr><td>ملصق حائط أو واجهة متجر</td><td>2&ndash;3 أمتار</td><td>20&ndash;30 سم</td></tr>
          <tr><td>لافتة أو سيارة أو لوحة مبنى</td><td>5&ndash;10 أمتار</td><td>50&ndash;100 سم</td></tr>
        </tbody>
      </table>
    </div>
    <p>وتفترض القاعدة رمزًا قصيرًا. فرابط يحمل نص حملة طويلًا يحتوي مربعات أكثر في العرض نفسه، فتصغر كل مربعة؛ وأضف نحو الثلث إلى العرض لكل مضاعفة للنص. وعند الشك اطبع أكبر &mdash; فالرمز الكبير لا يكلّف شيئًا إضافيًا.</p>

    <h2 id="quiet">الهامش الهادئ جزء من الرمز</h2>
    <p>يحتاج كل رمز QR هامشًا أبيض واضحًا حوله بعرض أربع مربعات، لتجد الكاميرا من أين يبدأ الرمز. والإطار الأبيض في الصورة أعلاه هو ذلك الهامش: مكتوب داخل النمط لا مضافًا من مصمم.</p>
    <p>وهو أيضًا أول ما يختفي. فالبطاقة تُرتَّب بقص الرمز على مربعاته السوداء الخارجية، أو يضع مصمم إطارًا رفيعًا «للتوازن»، أو تمتد خلفية داكنة إلى الحافة. وكل ذلك يزيل المرجع الذي تستخدمه الكاميرا.</p>
    <ul>
      <li><strong>أبقِ أربع مربعات بيضاء</strong> من الجهات الأربع. على عرض 4 سم يساوي ذلك نحو 5 مم لكل جهة.</li>
      <li><strong>ضع الرمز على أبيض،</strong> أو ضع لوحًا أبيض خلفه إن كان التصميم داكنًا.</li>
      <li><strong>لا تضع خط إطار ملاصقًا للنمط.</strong> الإطار خارج الهامش الأبيض مقبول؛ أما ملامسًا للمربعات فلا.</li>
      <li><strong>انتبه للمساحة الزائدة للقص.</strong> فإن قُصّت البطاقة فلا يجب أن يقصّ القصّ من الهامش.</li>
    </ul>

    <h2 id="contrast">التباين: رمز داكن وخلفية فاتحة</h2>
    <p>تبحث الكاميرات عن فرق في السطوع لا في اللون نفسه. فيجب أن يكون الرمز أغمق بوضوح من الخلفية؛ ونحو 4:1 نسبة سطوع هو الحد العملي، والأسود على الأبيض نحو 21:1.</p>
    <ul>
      <li><strong>داكن على فاتح، وليس العكس أبدًا</strong> للطباعة. فالرمز المعكوس (مربعات فاتحة على خلفية داكنة) تقرأه بعض الهواتف ولا تقرأه أخرى، وهذا أسوأ احتمال.</li>
      <li><strong>اللون مقبول إن بقي داكنًا.</strong> الكحلي والفيروزي الغامق والأخضر الحرجي والبنفسجي العميق كلها تعمل. أما الأصفر الفاتح والأزرق السماوي ومعظم الألوان الباهتة فلا.</li>
      <li><strong>احذر التباين المنخفض</strong> مثل أحمر على أخضر أو برتقالي على أبيض: فهي تبدو للمستشعر غير ما تبدو لعينك.</li>
      <li><strong>ملفات PNG الشفافة فخ.</strong> فالرمز بلا خلفية يعرض ما خلفه، فعلى صفحة داكنة تختفي المربعات. صدّر بخلفية بيضاء.</li>
    </ul>

    <h2 id="surface">السطح والضوء والحبر</h2>
    <p>الملف المثالي يفشل على المادة الخطأ. والورق المطفي أو التغليف المطفي هو الخيار الآمن؛ فالمعان يعكس أضواء السقف والنوافذ إلى الكاميرا. وتجنّب الأسطح المنحنية: فالرمز الملتف حول زجاجة أو عمود يتشوّه، والتشويه لا تصلحه تصحيح الأخطاء.</p>
    <p>وتحقق من الحبر أيضًا. الطباعة بمكبس نفث حبر رخيص على ورق رقيق قد تبدو رمادية لا سوداء، والرمز المطبوع على ورق كرافت أو ورق ملوّن يفقد التباين حتى لو كان الملف سليمًا.</p>

    <h2 id="too-small">متى يكون صغيرًا جدًا</h2>
    <p>الصورة التالية هي الرمز نفسه بحجم مقارب لما يصير عليه لو صغّرته ليلائم تخطيط بطاقة عمل مزدحمًا. جرّب مسحه من مسافة قراءة عادية وستشعر بما يشعر به العميل.</p>
    <figure class="guide-figure is-tiny">
      <img src="/img/guides/printed-qr-code-size-contrast-quiet-zone-ar.svg" alt="الرمز نفسه معروضًا صغيرًا جدًا" width="600" height="600" loading="lazy">
      <figcaption><strong>الرمز نفسه، أصغر من اللازم.</strong> بهذا الحجم تندمج المربعات أمام كاميرا الهاتف ويصير النمط لطخة رمادية. وقد يُمسح رمز بهذا الحجم بعدسة مثالية من 10 سم، ولهذا يكون اختباره بنفسك مضلّلًا بالضبط.</figcaption>
    </figure>

    <h2 id="test">فحص طباعة في خمس دقائق</h2>
    <ol>
      <li>اطبع نسخة واحدة بالحجم النهائي على المادة النهائية.</li>
      <li>قِس العرض المطبوع بمسطرة وقارنه بالجدول أعلاه.</li>
      <li>امسحه من المسافة المقصودة، في إضاءة الغرفة نفسها، والورقة ملصقة في مكانها.</li>
      <li>جرّبه على هاتفين، ومرة والضوء خلف الهاتف لا خلف الرمز.</li>
      <li>انظر إلى الهامش: هل يوجد أبيض من كل جهة، حتى بعد القص؟</li>
    </ol>

    <h2 id="mistakes">أخطاء تعبر مراجعة التصميم</h2>
    <ul>
      <li><strong>شعار فوق الرمز</strong> دون التحويل إلى تصحيح أخطاء عالٍ. فالمولّد يفعل ذلك، وبرنامج التصميم لا.</li>
      <li><strong>تصغير الرمز لتوازن التخطيط.</strong> أعد ترتيب النص بدلًا من ذلك.</li>
      <li><strong>«إنه يُمسح على هاتفي».</strong> فهاتفك كاميرا جيدة وأنت تعرف أين توجّهها. اختبر على هاتف قديم وفي إضاءة سيئة.</li>
      <li><strong>الطباعة على خلفية العلامة الملوّنة</strong> لأنها أجمل. أضف لوحًا أبيض.</li>
      <li><strong>معاينة الشاشة عند 300%.</strong> فالتكبير لا يثبت شيئًا عن حجم الطباعة؛ المسطرة وحدها تفعل.</li>
    </ul>
""",
            "faq": [
                ("هل يمكن أن يكون رمز QR كبيرًا جدًا؟",
                 "عمليًا لا. فالرموز الكبيرة جدًا تُمسح من مسافة أبعد، وتبقى قاعدة 10:1 سارية. والحد الحقيقي الوحيد هو ملاءمة النمط للتصميم."),
                ("هل يجب أن يكون الرمز أبيض وأسود؟",
                 "لا، لكنه يحتاج تباين سطوع قويًا. فالفيروزي الداكن على أبيض يعمل جيدًا، أما الرمادي الفاتح على أبيض أو أي نظام معكوس فلا."),
                ("لماذا توقف رمزي عن المسح بعد التغليف؟",
                 "التغليف اللامع يعكس الضوء إلى الكاميرا. استخدم تغليفًا مطفيًا، أو امسح من زاوية لا يقع فيها الانعكاس على الرمز."),
            ],
        },
    },
]
